"""
water_properties_db.py
"""

# Phase 2 Constants
PHASE_2_CONSTANTS = {
    "T_sat": 100.0,
    "L": 2257000.0,
    "rho_l_sat": 958.0, 
    "rho_v_sat": 0.598   
}

# Phase 1: Liquid Data
LIQUID_DATA = {
    4.0:   {"rho": 1000.0, "mu": 1.568e-3, "cp": 4204.0, "k": 0.561},
    20.0:  {"rho": 998.0,  "mu": 1.002e-3, "cp": 4182.0, "k": 0.598},
    50.0:  {"rho": 988.0,  "mu": 0.547e-3, "cp": 4181.0, "k": 0.644},
    75.0:  {"rho": 975.0,  "mu": 0.378e-3, "cp": 4193.0, "k": 0.671},
    100.0: {"rho": 958.0,  "mu": 0.279e-3, "cp": 4216.0, "k": 0.679}
}

# Phase 3: Vapor Data
VAPOR_DATA = {
    100.0: {"rho": 0.598, "mu": 1.20e-5, "cp": 2029.0, "k": 0.0248},
    150.0: {"rho": 0.516, "mu": 1.40e-5, "cp": 1980.0, "k": 0.0283},
    200.0: {"rho": 0.460, "mu": 1.62e-5, "cp": 1970.0, "k": 0.0331},
    300.0: {"rho": 0.380, "mu": 2.02e-5, "cp": 1995.0, "k": 0.0434},
    400.0: {"rho": 0.326, "mu": 2.43e-5, "cp": 2045.0, "k": 0.0540}
}

def get_properties_by_range(T_b, phase):
    """
    Fetches properties based on temperature ranges.
    """
    if phase == "liquid":
        if T_b < 12.0: return LIQUID_DATA[4.0]
        elif 12.0 <= T_b < 35.0: return LIQUID_DATA[20.0]
        elif 35.0 <= T_b < 62.5: return LIQUID_DATA[50.0]
        elif 62.5 <= T_b < 87.5: return LIQUID_DATA[75.0]
        else: return LIQUID_DATA[100.0]
        
    elif phase == "vapor":
        if T_b < 125.0: return VAPOR_DATA[100.0]
        elif 125.0 <= T_b < 175.0: return VAPOR_DATA[150.0]
        elif 175.0 <= T_b < 250.0: return VAPOR_DATA[200.0]
        elif 250.0 <= T_b < 350.0: return VAPOR_DATA[300.0]
        else: return VAPOR_DATA[400.0]