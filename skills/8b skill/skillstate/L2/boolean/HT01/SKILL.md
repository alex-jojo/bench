

**Decision Policy:**  
1. **If (a is true AND b is true) OR (a is true AND c is true), select Qinglan Hotel.**  
2. **If (d is true AND e is true) OR (d is true AND f is true), select Yunbo Hotel.**  
3. **If (b is true AND e is true) OR (b is true AND f is true), select Hechuan Hotel.**  
**Default:** Songting Hotel.  

**Rationale:**  
- **Condition 1** prioritizes early meetings (a) and train arrivals (b) or multi-night stays (c), aligning with cases where Qinglan Hotel was correct.  
- **Condition 2** links late arrivals (d) with first visits (e) or group travel (f), matching scenarios where Yunbo Hotel was valid.  
- **Condition 3** addresses train arrivals (b) with first visits (e) or group travel (f), resolving cases where Hechuan Hotel was correct.  
- The **default (Songting Hotel)** covers unobserved combinations of facts.  

**Uncertainty:**  
- **Condition 1** and **Condition 3** both involve (b AND e/f), which may overlap, but the first true condition takes precedence.  
- **Condition 2** excludes cases where d is true but e/f are false, but such scenarios lack observed data.  
- The default (Songting Hotel) remains untested in the provided evidence.  

This policy ensures all six facts (a, b, c, d, e, f) are used exactly once across the three conditions and assigns each label (Qinglan, Yunbo, Hechuan, Songting) uniquely.