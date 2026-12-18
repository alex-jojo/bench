---
name: state-prediction-tk05-h03
description: |
  Skill: Observed Valve Rules from Trajectory H03 with Reused Delta Logic
---

### Skill: Observed Valve Rules from Trajectory H03 with Reused Delta Logic

**Supported Rules:**  
1. **Valve V1 (A-B):**  
   - **Comparison Case LOW (A < B):**  
     - [reuse skill: valve-delta-rule-comparison-cases | when: comparison case LOW | provides: standardized delta vector for V1, V2, V3]  

2. **Valve V2 (B-C):**  
   - **Comparison Case LOW (B < C):**  
     - [reuse skill: valve-delta-rule-comparison-cases | when: comparison case LOW | provides: standardized delta vector for V1, V2, V3]  

3. **Valve V3 (C-D):**  
   - **Comparison Case LOW (C < D):**  
     - [reuse skill: valve-delta-rule-comparison-cases | when: comparison case LOW | provides: standardized delta vector for V1, V2, V3]  

**Unresolved Cases:**  
- **Comparison cases HIGH (e.g., A > B, B > C, C > D) and EQUAL (A = B, etc.)** for all valves are **not tested** in this trajectory.  
- **Other valve actions** (e.g., V1 with HIGH or EQUAL) are **not observed** and thus **not validated**.  

**Key Observations:**  
- The delta vector is applied **uniformly to all four tanks**, even if the valve only connects two.  
- The same delta vector is used **repeatedly** for the same comparison case (e.g., V1 with LOW).  
- **No evidence** exists for rules involving HIGH or EQUAL comparisons.  

**Caveats:**  
- These rules are **specific to the trajectory H03** and may not generalize to other scenarios.  
- The delta vector for V3 includes a **non-zero change to tank B**, which is not directly connected to V3. This suggests **additional unexplained logic** in the system.
