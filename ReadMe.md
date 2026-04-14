This is an electro-thermal steam generation optimizer built on strict conditions and precisie mathematical calculations based on the follwing topics;

1. Fluid Mechanics 
2. Heat Transfer 
3. Electromagnetism 
4. Kinematics 
5. Solid Mechanics

Main objective is to get the optimal length with a suitable material to a build a pipe inside a vacuum where the two ends are connected to a voltage source. User inserts water at an initial temperature from the starting point and expect a target temperature in the ending end. For this procedure heat generated thorugh the resistivity of the material and because the pipe is in a vacuum the outer wall is adiabatic.

conditions

1. steady-state
2. pressure constant at 1 atm
3. outer wall adiabatic because the system is in vacuum
4. fully developed internal flow
5. negligible pressure drop
6. negligible pipe expansion
7. water only
8. vapor phase velocity limited to 45 m/s for practical design to avoid erosion, noise and excessive pressure drop

Terms

Numbers 1,2 and 3 are for each phase such as liquid, two phase and vapor

Ti = initial temperature
Tf = final temperature
T_sat = saturated temperature (100 degree Celsius at 1 atm)
T_b,1 = bulk temperature at liquid phase
T_b,3 = bulk temperature at vapor phase
T_serv = Temperature of service of the material
T_wall = wall temperature of the pipe
T_melt = melting temperature of the material
Di = internal diameter
De = external diameter
c_1,2,3 = specific heat capacity of liquid, two phase, vapor
l_tot = total length
l_1,2,3 = length of tube in liquid, two phase, vapor
v_1,2,3 - velocity of fluid in liquid, two phase, vapor
Aw = cross sectional area pipe 
Ai = internal area of the tube 
th = thickness
L = latent heat at 1 atm
I = current
m_dot = mass flow
Re_1,2,3 = Reynold's number liquid, two phase, vapor
Nu_1,2,3 = Nusselt's number liquid, two phase, vapor
Pr_1,2,3 = Prandtl Number liquid, two phase, vapor
k_s = thermal conductivity of solid
k_1,2,3 = thermal conductivity of liquid, two phase, vapor
rho_1,2,3 = density of liquid, two phase, vapor
rho_s = density of material
M_s = mass of the material
t_1,2,3 = time for each phase liquid, two phase, vapor
t_tot = total time
mu_1,2,3 = dynamic viscosity of liquid, two phase, vapor
r_s = electrical resistivity of material

Inputs

1. initial temperature = Ti
2. final temperature = Tf
3. current = I
4. mass flow rate = m_dot
5. material (material properties are automatically chosen)
6. maximum allowable wall temperature = T_wall,max

Outputs

1. inner diameter = Di
2. outer diameter = De
3. thickness = th
4. total length = l_tot
5. total_time = t_tot
6. total voltage = V
7. total mass = M_s
8. outer wall temperature = T_wall,out
9. whether selected material is suitable by checking (T_wall,out < T_serv)

Constraints

1. 0 < Ti < T_sat < Tf < 400
2. 0 < Di < De
3. 0 < th
4. 0 < I

