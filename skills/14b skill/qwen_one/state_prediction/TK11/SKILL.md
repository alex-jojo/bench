

### Valve Operation Rules Based on Trajectory Analysis

**Skill Description**  
Each valve (V1, V2, V3) modifies the water levels of its assigned tanks based on the comparison between the left and right tanks it connects. The changes follow deterministic rules derived from observed trajectories, with adjustments to prevent negative levels.

---

#### **V1 (A and B)**  
**Comparison Cases:**  
- **HIGH (A > B):**  
  - A decreases by 1, B increases by 1.  
- **LOW (A < B):**  
  - A increases by 1, B decreases by 1.  
- **EQUAL (A = B):**  
  - A decreases by 1, B increases by 1.  

**Example:**  
- H01: [6,6,4,3] → V1 (EQUAL) → [5,7,4,3].  

---

#### **V2 (B and C)**  
**Comparison Cases:**  
- **HIGH (B > C):**  
  - D decreases by 1 (no change to B or C).  
- **LOW (B < C):**  
  - D increases by 1 (no change to B or C).  
- **EQUAL (B = C):**  
  - D remains unchanged.  

**Example:**  
- H01: [5,7,4,3] → V2 (HIGH) → [5,7,4,2].  

---

#### **V3 (C and D)**  
**Comparison Cases:**  
- **HIGH (C > D):**  
  - B decreases by 1, C decreases by 1, D increases by 1 (if D ≥ 0).  
- **LOW (C < D):**  
  - B increases by 1, C increases by 1, D decreases by 1 (if D ≥ 0).  
- **EQUAL (C = D):**  
  - B decreases by 1, C increases by 1, D decreases by 1.  

**Example:**  
- H02: [4,6,4,4] → V3 (EQUAL) → [4,5,5,3].  

---

#### **Unresolved Cases**  
- **V3 (HIGH):** Some trajectories (e.g., H01 step 4) show D unchanged when C > D, conflicting with the rule. This may indicate edge cases (e.g., D = 0) or data inconsistencies.  
- **V3 (LOW):** Trajectories like H17 step 1 (C < D) show B increasing by 1, but no changes to C or D, which may require further validation.  

---

#### **Application Notes**  
- Always apply changes **simultaneously** to all tanks.  
- Clamp levels to **0** if negative adjustments occur.  
- Use trajectory IDs (e.g., H01, H02) as references for observed behavior.  

This rule set aligns with most successful trajectories and provides a consistent framework for predicting valve outcomes.