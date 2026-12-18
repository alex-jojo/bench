---
name: state-prediction-tk03-h10
description: |
  Applies Valve V2 delta rules using shared delta vector logic for EQUAL and HIGH comparison cases
---

### Skill: Valve V2 Delta Rules with Shared Vector Application  
**Applicability:**  
- **EQUAL (B == C):** [reuse skill: valve-delta-vector-application | when: V2 EQUAL | provides: [-1,0,-1,0]]  
- **HIGH (B > C):** [reuse skill: valve-delta-vector-application | when: V2 HIGH | provides: [0,0,0,+1]]  
- **LOW (B < C):** Unresolved (no observed cases in trajectory H10)  

**Observations from Trajectory H10:**  
- **EQUAL Case:**  
  - Initial state `[2, 3, 3, 7]` → Reuse `[reuse skill: valve-delta-vector-application | when: V2 EQUAL | provides: [-1,0,-1,0]]` produces `[1, 3, 2, 7]` matching the step outcome.  
- **HIGH Case:**  
  - Steps 2–4 show B (3) > C (2) repeatedly. Reuse `[reuse skill: valve-delta-vector-application | when: V2 HIGH | provides: [0,0,0,+1]]` increases D by 1 each time, aligning with the observed `[1, 3, 2, 7] → [1, 3, 2, 8] → [1, 3, 2, 9] → [1, 3, 2, 10]`.  

**Unresolved Possibility:**  
- The **LOW** case (B < C) has no recorded instances in the provided trajectory. While the rules for EQUAL and HIGH are validated via reuse, the delta for LOW remains undetermined and could vary based on untested scenarios.  

**Note:** This skill applies only to valve V2 and assumes the public valve assignments (V1: A/B, V2: B/C, V3: C/D). Other valves (V1, V3) are not addressed in this trajectory.
