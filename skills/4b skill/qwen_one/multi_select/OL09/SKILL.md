

**Skill Output:**  
The reusable skill identifies required sections based on the following rules:  
1. **"Appointment" (a)** is always required.  
2. **"Onboarding contact" (b)** is added when `cross_city_move` is true.  
3. **"Equipment handover" (d)** is added when `cross_city_move` is true.  
4. **"Relocation support" (e)** is added when `cross_city_move` is false.  
5. **"Remote access" (f)** is added when `normally_remote` is true and `cross_city_move` is false.  
6. **"Anniversary benefit" (y)** is added when `normally_remote` is true.  
7. **"Referral award" (x)** is added when `support_requested` is true.  
8. **"Training schedule" (c)** is added when `cohort_training` is true.  

**Unresolved Cases:**  
- **"Relocation support" (e)** is added in R02 (cross_city_move false, support_requested false), suggesting a possible exception or policy variation.  
- **"Remote access" (f)** is not added in R20 (normally_remote true, cross_city_move true), conflicting with the rule.  

**Key Evidence:**  
- R02 (cross_city_move false) adds **e** and **y**.  
- R05 (cross_city_move true) adds **d** and **y**.  
- R07 (cross_city_move true) adds **b** and **y**.  
- R20 (normally_remote true, cross_city_move true) adds **d** and **x** but not **y**, indicating a possible exception.  

**Conclusion:**  
The skill applies the above rules, prioritizing **a** as a mandatory section, and uses the five facts to determine other sections. Unresolved cases (e.g., R02 and R20) require further policy clarification.