---
name: state-prediction-tk06-h05
description: |
  Skill: Valve Effects Based on Comparison
---

### Skill: Valve Effects Based on Comparison

**Rules for Valves (Observed from Trajectory H05):**

- **V2 (B and C):**
  - **LOW (B < C):**  
    - A increases by 1.  
    - B remains unchanged.  
    - C decreases by 1.  
    - D decreases by 1.  
  - **HIGH (B > C):**  
    - C increases by 1.  
    - D decreases by 1.  
    - A and B remain unchanged.  
  - **EQUAL:** *Untested.*

- **V3 (C and D):**
  - **HIGH (C > D):**  
    - B increases by 1.  
    - C decreases by 1.  
    - D increases by 1.  
  - **LOW (C < D):**  
    - B increases by 1.  
    - D decreases by 1.  
    - C remains unchanged.  
  - **EQUAL:** *Untested.*

- **V1 (A and B):**  
  - *No data provided; effects unknown.*

**Applicability:**  
These rules are derived from the trajectory H05, where valve openings resulted in specific level changes. The observed patterns hold for the given comparisons (LOW/HIGH) but cannot be generalized to EQUAL cases or other valves.  

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves are untested.  
- **V1** effects are entirely unknown due to lack of data.  

**Example Evidence:**  
- In H05, opening V2 (LOW) increased A by 1 and decreased C/D by 1, aligning with the rule.  
- Opening V3 (HIGH) increased B by 1 and adjusted C/D accordingly, confirming the rule.  

**Note:** This skill applies only to the observed cases and cannot infer untested scenarios.
