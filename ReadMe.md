IMPORTANT INSTRUCTIONS

To run the python program only, open your terminal and run : python calculator.py

To run the live dashboard open your terminal and run : python app.py
and open another new terminal, type : cd dashboard-ui 
and in the same terminal type: run npm dev

PROJECT INFORMATION

This is an electro-thermal steam generation optimizer built on strict conditions and precise mathematical calculations based on the follwing topics;

1. Fluid Mechanics 
2. Heat Transfer 
3. Electromagnetism 
4. Kinematics 
5. Solid Mechanics

Main objective is to get the optimal length with a suitable material to a build a pipe inside a vacuum where the two ends are connected to a voltage source. User inserts water at an initial temperature from the starting point and expect a target temperature in the ending point. For this procedure heat is generated through resistivity of the material and because the pipe is in a vacuum the outer wall is adiabatic.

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

1. Ti = initial temperature
2. Tf = final temperature
3. T_sat = saturated temperature (100 degree Celsius at 1 atm)
4. T_b,1 = bulk temperature at liquid phase
5. T_b,3 = bulk temperature at vapor phase
6. T_serv = Temperature of service of the material
7. T_wall = wall temperature of the pipe
8. T_melt = melting temperature of the material
9. Di = internal diameter
10. De = external diameter
11. c_1,2,3 = specific heat capacity of liquid, two phase, vapor
12. l_tot = total length
13. l_1,2,3 = length of tube in liquid, two phase, vapor
14. v_1,2,3 - velocity of fluid in liquid, two phase, vapor
15. Aw = cross sectional area pipe 
16. Ai = internal area of the tube 
17. th = thickness
18. L = latent heat at 1 atm
19. I = current
20. m_dot = mass flow
21. Re_1,2,3 = Reynold's number liquid, two phase, vapor
22. Nu_1,2,3 = Nusselt's number liquid, two phase, vapor
23. Pr_1,2,3 = Prandtl Number liquid, two phase, vapor
24. k_s = thermal conductivity of solid
25. k_1,2,3 = thermal conductivity of liquid, two phase, vapor
26. rho_1,2,3 = density of liquid, two phase, vapor
27. rho_s = density of material
28. M_s = mass of the material
29. t_1,2,3 = time for each phase liquid, two phase, vapor
30. t_tot = total time
31. mu_1,2,3 = dynamic viscosity of liquid, two phase, vapor
32. r_s = electrical resistivity of material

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
5. T_wall,max > Tf
6. m_dot > 0

