import math
from flask import Flask, request, jsonify
from flask_cors import CORS
from data_library.materials_db import get_material_properties
from data_library.water_properties_db import get_properties_by_range, PHASE_2_CONSTANTS

app = Flask(__name__)
CORS(app) # Allows React to communicate with this server

@app.route('/api/optimize', methods=['POST'])
def optimize():
    try:
        data = request.json
        
        # 1. Extract inputs from React
        Ti = float(data.get('Ti'))
        Tf = float(data.get('Tf'))
        I = float(data.get('I'))
        m_dot = float(data.get('m_dot'))
        T_wall_max = float(data.get('T_wall_max'))
        material_name = data.get('material')

        T_sat = PHASE_2_CONSTANTS["T_sat"]

        # 2. Server-side Validation
        if not (0 < Ti < T_sat): return jsonify({"error": f"Ti must be between 0 and {T_sat}."}), 400
        if not (T_sat < Tf < 400): return jsonify({"error": f"Tf must be between {T_sat} and 400."}), 400
        if I <= 0: return jsonify({"error": "Current must be > 0."}), 400
        if m_dot <= 0: return jsonify({"error": "Mass flow must be > 0."}), 400
        if T_wall_max <= Tf: return jsonify({"error": "T_wall_max must be > Tf."}), 400

        # Fetch Material Data
        mat = get_material_properties(material_name)
        r_s, k_s, rho_s, T_serv, T_melt = mat["rho_e"], mat["k_s"], mat["rho_s"], mat["T_serv"], mat["T_melt"]
        pie = math.pi
        L = PHASE_2_CONSTANTS["L"]

        T_b_3 = (T_sat + Tf) / 2
        props_3 = get_properties_by_range(T_b_3, "vapor")
        rho_3 = props_3["rho"]
        Di = math.sqrt((4 * m_dot) / (45 * rho_3 * pie))

        mu_3, c_3, k_3 = props_3["mu"], props_3["cp"], props_3["k"]
        Re_3 = (4 * m_dot) / (mu_3 * pie * Di)
        Pr_3 = (mu_3 * c_3) / k_3
        Nu_3 = 0.023 * (Re_3**0.8) * (Pr_3**0.4)
        h_3 = (Nu_3 * k_3) / Di
        q_prime = h_3 * pie * Di * (T_wall_max - T_b_3)

        T_b_1 = (T_sat + Ti) / 2
        props_1 = get_properties_by_range(T_b_1, "liquid")
        c_1 = props_1["cp"]
        
        Q_dot_1 = m_dot * c_1 * (T_sat - Ti)
        Q_dot_2 = m_dot * L
        Q_dot_3 = m_dot * c_3 * (Tf - T_sat)
        
        l_1, l_2, l_3 = Q_dot_1 / q_prime, Q_dot_2 / q_prime, Q_dot_3 / q_prime
        l_tot = l_1 + l_2 + l_3

        P = Q_dot_1 + Q_dot_2 + Q_dot_3
        Aw = (I**2 * r_s * l_tot) / P
        De = math.sqrt((4 * Aw) / pie + Di**2) 
        th = (De - Di) / 2

        rho_1 = props_1["rho"]
        Ai = (pie * Di**2) / 4
        v_1 = m_dot / (rho_1 * Ai)
        t_1 = l_1 / v_1
        t_3 = l_3 / 45.0
        
        rho_2 = PHASE_2_CONSTANTS["rho_v_sat"]
        v_2 = m_dot / (rho_2 * Ai)
        t_2 = (l_2 / v_1) if v_2 == v_1 else (l_2 / (v_2 - v_1) * math.log(v_2 / v_1))
        t_tot = t_1 + t_2 + t_3

        V = P / I
        M_s = Aw * l_tot * rho_s

        q_triple_prime = P / (Aw * l_tot)
        delta_T_wall = ((q_triple_prime * De**2) / (8 * k_s)) * math.log(De / Di) - (q_triple_prime * (De**2 - Di**2)) / (16 * k_s)
        T_wall_out = T_wall_max + delta_T_wall
        
        is_safe = (T_wall_out < T_serv) and (T_wall_out < T_melt)
        
        msg = f"{mat['name']} is within limits." if is_safe else f"Outer wall temp ({T_wall_out:.1f} °C) exceeds limits for {mat['name']}."

        # 3. Send results back to React
        return jsonify({
            "Di": Di, "De": De, "th": th, "l_tot": l_tot, 
            "t_tot": t_tot, "V": V, "M_s": M_s, 
            "T_wall_out": T_wall_out, "is_safe": is_safe,
            "message": msg
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)