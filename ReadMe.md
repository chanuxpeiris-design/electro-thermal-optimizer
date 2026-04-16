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

Calculation steps

1. First we determine Di, here as we consider Tf > T_sat, there's a vapor phase and for optimal conditions in the vapor phase, the velocity of vapor should be 45 m/s and we use this to get the Di. First we need to get the bulk temperature at vapor phase T_b,3 = (T_sat + Tf)/2 and for this T_b,3 value, it's corresponding density value. Then; Di = ((4.m_dot)/(45.rho_3.pie))**1/2

direct usable values : T_b,3 and Di

2. Then we find q prime (q'). we consider phase 3 as the highest wall temperature occurs at vapor phase because the heat coefficient is the lowest. Because q' is constant, applying this q' guarantees the wall will never exceed T_wall,max in phase 1 or 2 as their h values are much higher. First we find the Reynold's number using Re_3 = (4.m_dot)/(mu_3.pie.Di) then need to find the Prandtl number: Pr_3 = (mu_3.c_3)/(k_3) and all the mu, c and k values should be related to bulk temperature T_b,3. After that Nusselt's number should be calculated using Nu_3 = 0.023.Re_3**0.8.Pr_3**0.4 and after that heat transfer co-efficient h_3 = (Nu_3.k_3)/Di then after finding h_l substitute it into q' = h_3.pie.Di.(T_wall,max - T_b,3)

direct usable values : q'

3. Finding the lengths for each phase. General equation we'll be using L = Q_dot/q' where q' is constant for all the phases and we use the earlier calculated value. for phase 1 Q_dot,1 = m_dot.c_1.(Tsat - Ti) for phase 2 Q_dot,2 = m_dot.L for phase 3 Q_dot,3 = m_dot.c_3.(Tf - T_sat) then substitute the taken values into general equation and find the lengths of each phase to get the final length l_tot = l_1 + l_2 + l_3

4. Then to find thickness (th), first we find Aw using P = I**2.R where R = (r_s.l_tot)/Aw and Aw = (pie.(De**2 - Di**2))/4 substitute for De where De = ((4.Aw)/pie + Di)**0.5 and then we calculate th = (De - Di)/2

5. Finding the total time: the general equation t = l/v where for phases 1 is found using the equation m_dot = rho_1. Ai.v_1 where Ai = (pie.Di**2)/4 and t_1 = l_1/v1  for phase 3 we already know v_3 = 45 m/s so t_3 = l_3/45 . For phase 2 there's an acceleration from v1 to v2 so v2 = m_dot/(rho_2.Ai) and t_2 = l_2/(v2 - v1).ln(v2/v1) and add one by one to get t_tot = t1 + t2 + t3

6. To find the voltage we use V = P/I where P = Q_dot,tot = Q_dot,1 + Q_dot,2 + Q_dot,3

7. To find the mass of the solid we use M_s = Aw.l_tot.rho_s

8. Lastly we find the outer wall temperature, here we use q''' - P/(Aw.l_tot) and delta T_wall = ((q'''.De**2)/8.k_s).ln(De/Di) - (q'''.(De**2 - Di**2)/16.k_s) then using the equation T_wall,out = T_wall,max + delta T_wall
Final output -> if T_wall,out < T_serv then the material is safe to use.

