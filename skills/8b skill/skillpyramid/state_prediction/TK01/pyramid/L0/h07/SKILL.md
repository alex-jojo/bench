---
name: state-prediction-tk01-h07
description: |
  Skill: Valve Delta Rules and Unresolved Cases
---

### Skill: Valve Delta Rules and Unresolved Cases  

**Supported Rules:**  
- **V1 (A and B):**  
  - **EQUAL (A == B):** Delta `[0, +1, 0, 0]` (e.g., step 2: [4,4,5,4] → [4,5,5,4]).  
  - **LOW (A < B):** Delta `[-1, +1, 0, 0]` (e.g., step 4: [4,5,5,4] → [3,6,5,4]).  
- **V2 (B and C):**  
  - **EQUAL (B == C):** Delta `[0, 0, +1, 0]` (e.g., step 1: [4,4,4,4] → [4,4,5,4]).  
  - **LOW (B < C):** Delta `[0, +1, +1, 0]` (e.g., step 3: [4,4,5,4] → [4,5,6,4]).  
- **V3 (C and D):**  
  - **HIGH (C > D):** Delta `[0, 0, +1, 0]` (e.g., step 5: [3,6,5,4] → [4,6,6,4]).  

**Unresolved Cases:**  
- **V1 (HIGH A > B):** No observed data.  
- **V2 (HIGH B > C):** No observed data.  
- **V3 (LOW C < D or EQUAL C == D):** No observed data.  

**Observations:**  
- The trajectory **H07** failed to reach the goal `[7,5,9,4]` within 6 steps.  
- The rules are derived from steps where valves were opened with known comparison cases.  
- Unresolved cases cannot be inferred from this trajectory and require further experimentation.  

**Note:** This skill applies to the given instance and assumes the rules are consistent across all valid comparisons. Untested scenarios (e.g., HIGH comparisons) may behave differently.
