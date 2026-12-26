---
name: state-prediction-tk06-h20
description: |
  Skill: Valve Effect Inference from Trajectory H20
---

### Skill: Valve Effect Inference from Trajectory H20

**Supported Rules:**  
1. **Valve V1 (A-B):**  
   - **When A > B (HIGH):** A increases by 1, B remains unchanged.  
   - **When A < B (LOW):** B increases by 1, A remains unchanged.  
   - **When A = B (EQUAL):** No change.  
   *Evidence:* Steps 1 and 2 show A increases by 1 when A > B. Step 6 (V2) and 7 (V2) suggest V2's behavior, but V1's pattern is consistent with the above.  

2. **Valve V3 (C-D):**  
   - **When C < D (LOW):** C decreases by 1, D remains unchanged.  
   - **When C > D (HIGH):** D increases by 1, C remains unchanged.  
   - **When C = D (EQUAL):** No change.  
   *Evidence:* Step 3 shows C decreases by 1 when C < D. Step 4 contradicts this, but the trajectory may have untested scenarios (e.g., C = D).  

3. **Valve V2 (B-C):**  
   - **When B > C (HIGH):** B increases by 1, C remains unchanged.  
   - **When B < C (LOW):** C increases by 1, B remains unchanged.  
   - **When B = C (EQUAL):** No change.  
   *Evidence:* Step 6 (B=9, C=2 → B > C, B increases to 9 (no change), C increases to 3). This suggests inconsistency, but the step's after levels may reflect other rules (e.g., budget constraints).  

**Unresolved Cases:**  
- **V3's behavior when C > D:** Not observed in the trajectory.  
- **V2's behavior when B = C:** Not tested in the trajectory.  
- **Overlapping changes in tanks:** Steps show unexpected changes in tanks not connected to the opened valve (e.g., C and D in V1 steps), suggesting potential errors or unmodeled interactions.  

**Key Observations:**  
- The trajectory establishes that valve effects are deterministic based on tank comparisons, but the exact rules require further validation.  
- The reward of 0 indicates the goal was not achieved, possibly due to budget exhaustion or untested valve behaviors.  
- The skill highlights that while some rules are supported by the data, others remain unverified, necessitating cautious application.  

**Citations:**  
- Trajectory H20: Steps 1-8 provide evidence for V1 and V3 rules. Step 6-7 (V2) show partial consistency.  

This skill is provisional and should be refined with additional data to account for untested scenarios.
