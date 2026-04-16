import math
import sys
from data_library.materials_db import get_material_properties
from data_library.water_properties_db import get_properties_by_range, PHASE_2_CONSTANTS

def get_valid_float(prompt, condition_func, error_msg):
    """
    Helper function to ensure user inputs a valid float that meets physical constraints.
    """
    while True:
        try:
            value = float(input(prompt))
            if condition_func(value):
                return value
            else:
                print(f"Constraint Error: {error_msg}")
        except ValueError:
            print("Type error: Please enter a valid numerical value.")

def run_optimizer():
    print("")
    print("Electro-thermal Steam Generation Optimizer...")
    print("")
    
    T_sat = PHASE_2_CONSTANTS["T_sat"]
    
    # Constraint: 0 < Ti < T_sat
    Ti = get_valid_float(
        "Enter Initial Temperature (Ti) [°C] (0 < Ti < 100): ",
        lambda x: 0 < x < T_sat,
        f"Initial temperature must be liquid water (between 0 and {T_sat} °C)."
    )
    
    # Constraint: T_sat < Tf < 400
    Tf = get_valid_float(
        f"Enter Final Temperature (Tf) [°C] ({T_sat} < Tf < 400): ",
        lambda x: T_sat < x < 400,
        f"Final temperature must be superheated steam (between {T_sat} and 400) °C."
    )
    
    # Constraint: I > 0
    I = get_valid_float(
        "Enter Current (I) [A] (must be > 0): ",
        lambda x: x > 0,
        "Current must be greater than zero."
    )
    
    # Constraint: m_dot > 0
    m_dot = get_valid_float(
        "Enter Mass Flow Rate (m_dot) [kg/s] (Must be > 0): ",
        lambda x: x > 0,
        "Mass flow rate must be strictly positive."
    )

    # Material selection
    while True:
        material_name = input("Enter Material (nichrome, ss304, inconel718, titanium, tungsten): ")
        try:
            mat = get_material_properties(material_name)
            break # if valid material found, exit loop
        except ValueError as e:
            print(f"Input Error: {e}")

    # The wall must be hotter than the target steam, otherwise q' is negative.
    T_wall_max = get_valid_float(
        f"Enter Max Allowable Wall Temp [°C] (must be > {Tf}): ",
        lambda x: x > Tf,
        "Wall temperature must be hotter than the final steam temperature to ensure outward heat transfer."
    )

    # Extracting material data
    r_s = mat["rho_e"]
    k_s = mat["k_s"]
    rho_s = mat["rho_s"]
    T_serv = mat["T_serv"]
    T_melt = mat["T_melt"]

    pie = math.pi
    L = PHASE_2_CONSTANTS["L"]

    print("Calculating optimized parameters...")

    # 1. Determine Di
    T_b_3 = (T_sat + Tf) / 2
    props_3 = get_properties_by_range(T_b_3, "vapor")
    rho_3 = props_3["rho"]
    
    Di = math.sqrt((4 * m_dot) / (45 * rho_3 * pie))

    # 2. Determine q prime (q')
    mu_3 = props_3["mu"]
    c_3 = props_3["cp"]
    k_3 = props_3["k"]
    
    Re_3 = (4 * m_dot) / (mu_3 * pie * Di)
    Pr_3 = (mu_3 * c_3) / k_3
    Nu_3 = 0.023 * (Re_3**0.8) * (Pr_3**0.4)
    h_3 = (Nu_3 * k_3) / Di
    
    q_prime = h_3 * pie * Di * (T_wall_max - T_b_3)

    # 3. Determine lengths
    T_b_1 = (T_sat + Ti) / 2
    props_1 = get_properties_by_range(T_b_1, "liquid")
    c_1 = props_1["cp"]
    
    Q_dot_1 = m_dot * c_1 * (T_sat - Ti)
    Q_dot_2 = m_dot * L
    Q_dot_3 = m_dot * c_3 * (Tf - T_sat)
    
    l_1 = Q_dot_1 / q_prime
    l_2 = Q_dot_2 / q_prime
    l_3 = Q_dot_3 / q_prime
    l_tot = l_1 + l_2 + l_3

    # 4. Determine thickness (th)
    Q_dot_tot = Q_dot_1 + Q_dot_2 + Q_dot_3
    P = Q_dot_tot  
    
    Aw = (I**2 * r_s * l_tot) / P
    De = math.sqrt((4 * Aw) / pie + Di**2) 
    th = (De - Di) / 2

    # 5. Determine total time
    rho_1 = props_1["rho"]
    Ai = (pie * Di**2) / 4
    
    v_1 = m_dot / (rho_1 * Ai)
    t_1 = l_1 / v_1
    
    v_3 = 45.0
    t_3 = l_3 / v_3
    
    rho_2 = PHASE_2_CONSTANTS["rho_v_sat"]
    v_2 = m_dot / (rho_2 * Ai)
    
    # Edge case: If v1 == v2 
    if v_2 == v_1:
        t_2 = l_2 / v_1
    else:
        t_2 = l_2 / (v_2 - v_1) * math.log(v_2 / v_1)
    
    t_tot = t_1 + t_2 + t_3

    # 6. Determine voltage
    V = P / I

    # 7. Determine mass of solid
    M_s = Aw * l_tot * rho_s

    # 8. Determine outer wall temperature
    q_triple_prime = P / (Aw * l_tot)
    
    delta_T_wall = ((q_triple_prime * De**2) / (8 * k_s)) * math.log(De / Di) - (q_triple_prime * (De**2 - Di**2)) / (16 * k_s)
    T_wall_out = T_wall_max + delta_T_wall
    
    is_safe = (T_wall_out < T_serv) and (T_wall_out < T_melt)

    print("")
    print("OPTIMIZATION RESULTS")
    print("")
    print(f"1. Inner Diameter (Di):      {Di:.4f} m")
    print(f"2. Outer Diameter (De):      {De:.4f} m")
    print(f"3. Thickness (th):           {th:.4f} m")
    print(f"4. Total Length (l_tot):     {l_tot:.2f} m")
    print(f"5. Total Time (t_tot):       {t_tot:.2f} s")
    print(f"6. Total Voltage (V):        {V:.2f} V")
    print(f"7. Total Mass (M_s):         {M_s:.2f} kg")
    print(f"8. Outer Wall Temp:          {T_wall_out:.2f} C")
    print(",")
    
    if is_safe:
        print(f"Safety Status: Material is Safe ({mat['name']} is within limits).")
    else:
        print(f" Safety Status: Material Failure (cannot withstand the heat).")
        print(f" Outer wall temp ({T_wall_out:.1f} °C) exceeds limits for {mat['name']}.")
        print(f" Max Service: {T_serv} °C | Melting: {T_melt} °C")
        print(" Suggestion: lower the current (I) or use a material with higher thermal resistance.")

if __name__ == "__main__":
    try:
        run_optimizer()
    except KeyboardInterrupt:
        print("\nOptimization cancelled by user.")
        sys.exit(0)