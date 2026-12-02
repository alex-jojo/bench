

**Skill: Valve Effect Rules Based on Tank Comparisons**  
**Applicable to Valves V1, V2, V3**  

**V1 (A/B):**  
- **EQUAL (A = B):** A decreases by 1, B increases by 1.  
- **LOW (A < B):** A increases by 1, B decreases by 1.  
- **HIGH (A > B):** A increases by 1, B decreases by 1.  

**V2 (B/C):**  
- **EQUAL (B = C):** B decreases by 1, C increases by 1.  
- **HIGH (B > C):** B decreases by 1, C increases by 1.  
- **LOW (B < C):** B increases by 1, C decreases by 1.  

**V3 (C/D):**  
- **EQUAL (C = D):** C increases by 1, D decreases by 1.  
- **HIGH (C > D):** C decreases by 1, D remains unchanged.  
- **LOW (C < D):** D increases by 1, C remains unchanged.  

**Unresolved Cases:**  
- **H01 (V2 step):** After opening V2, D changes from 3 to 2, conflicting with the rule that V2 only affects B/C. This suggests a data inconsistency or misinterpretation of valve effects.  
- **H08 (V1 step):** When B > A (HIGH), V1 causes A+1, B-2 (instead of A+1, B-1), violating the rule for HIGH comparisons.  

**Supporting Trajectories:**  
- **H01 (V1):** EQUAL → A-1, B+1.  
- **H02 (V3):** EQUAL → C+1, D-1; HIGH → C-1.  
- **H05 (V1):** EQUAL → A-1, B+1.  
- **H07 (V1):** LOW → A+1, B-1.  
- **H08 (V1):** HIGH → A+1, B-2 (conflict).  

**Note:** The rules are derived from consistent patterns in most trajectories, with exceptions noted. Further analysis is needed to resolve discrepancies.