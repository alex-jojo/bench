---
name: state-prediction-tk08-h06
description: |
  Skill: Valve V2 Behavior in HIGH Case
---

### Skill: Valve V2 Behavior in HIGH Case

**Supported Rule:**  
When **V2** is opened and **B > C** (HIGH), the change vector is **[0, +1, -1, 0]**. This increases **B** by 1 and decreases **C** by 1. This is confirmed by steps 2–5 in trajectory **H06**, where repeated use of V2 under the HIGH condition consistently applies this delta.

**Applicability:**  
This rule applies to **V2** when the comparison between **B** and **C** is **HIGH** (B > C). It is directly supported by the observed transitions in the trajectory.

**Unresolved Cases:**  
- **V3** in the **EQUAL** case (C = D): The observed change vector is **[1, 0, 0, 0]** (step 1 of H06), but this is based on a single data point. No other instances of V3 are provided to confirm this behavior. Alternative explanations (e.g., unrelated changes due to other valves) cannot be ruled out.
- **V1** and **V3** in other comparison cases (LOW, HIGH) are not tested in this trajectory and remain unverified.

**Evidence:**  
- Trajectory **H06** confirms the V2 HIGH case rule.  
- The V3 EQUAL case change is observed once but lacks sufficient data to generalize.  

**Note:** A single example cannot establish an "always" or "never" rule. For V3, further testing is required to validate its behavior in EQUAL or other cases.
