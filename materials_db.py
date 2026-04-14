"""
materials_db.py
Database for material properties used in the electro-thermal steam generation optimizer.
"""

# Properties included: 
#   -rho_e: Electrical Resistivity (Ohm*m)
#   -k_s: Thermal Conductivity (W/m*K)
#   -rho_s: Density (kg/m**3)
#   -T_melt: Melting Temperature (Celsius)
#   -T_serv: Maximum Service Temperature (Celsius)

MATERIALS = {
    "nichrome": {
        "name": "Nichrome 80/20",
        "rho_e": 1.1e-6,
        "k_s": 11.3,
        "rho_s": 8400.0,
        "T_melt": 1400.0,
        "T_serv": 1200.0
    },
    "ss304": {
        "name": "Stainless Steel 304",
        "rho_e": 7.2e-7,
        "k_s": 16.2,
        "rho_s": 8000.0,
        "T_melt": 1400.0,
        "T_serv": 870.0
    },
    "inconel718": {
        "name": "Inconel 718",
        "rho_e": 1.2e-6,
        "k_s": 11.4,
        "rho_s": 8190.0,
        "T_melt": 1336.0,
        "T_serv": 980.0
    },
    "titanium": {
        "name": "Titanium (Grade 2)",
        "rho_e": 4.8e-7,
        "k_s": 16.4,
        "rho_s": 4506.0,
        "T_melt": 1668.0,
        "T_serv": 425.0 
    },
    "tungsten": {
        "name": "Tungsten",
        "rho_e": 5.6e-8,
        "k_s": 173.0,
        "rho_s": 19300.0,
        "T_melt": 3422.0,
        "T_serv": 2500.0 
    }
}

def get_material_properties(material_key: str) -> dict:
    """
    Fetches the thermal and electrical properties for a given material.
    Args:
        material_key (str): The string identifier for the material 
                            (e.g., 'nichrome', 'ss304').                       
    Returns:
        dict: A dictionary containing the material properties.   
    Raises:
        ValueError: If the user inputs a material not in the database.
    """
    clean_key = material_key.strip().lower()
    
    if clean_key in MATERIALS:
        return MATERIALS[clean_key]
    else:
        available = ", ".join(MATERIALS.keys())
        raise ValueError(f"Material '{material_key}' not found. Available materials: {available}")
