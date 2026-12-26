---
name: state-prediction-tk03-h03
description: |
  Skill: Valve Effect Rules with Reuse of Shared Adjustment Logic for Deterministic Tank Changes
---

### Skill: Valve Effect Rules with Reuse of Shared Adjustment Logic for Deterministic Tank Changes

**Supported Rules:**  
1. **Valve V1 (A and B):**  
   - **HIGH (A > B):** A increases by 1, B remains unchanged.  
     *Example:* Trajectory H03 step 3: A=7 → 8, B=5 → 5.  
   - **LOW (A < B):** A decreases by 1, B increases by 1.  
     *Untested, but inferred from symmetry.*  
   - **EQUAL:** Untested (no observed cases in trajectory).  

2. **Valve V2 (B and C):**  
   - **LOW (B < C):** B decreases by 1, C increases by 1.  
     *Example:* Trajectory H03 step 1: B=6 → 5, C=10 → 11.  
   - **EQUAL (B = C):** B decreases by 1, C decreases by 1.  
   - **HIGH (B > C):** Unresolved (no observed pattern).  

3. **Valve V3 (C and D):**  
   - **EQUAL (C = D):** C decreases by 1, D unchanged.  
     *Example:* Trajectory H03 step 2: C=11 → 10, D=6 → 6.  
   - **LOW (C < D):** C increases by 1, D decreases by 1.  
     *Untested, but inferred from symmetry.*  
   - **HIGH (C > D):** Unresolved (no observed pattern).  

**Applicability:**  
These rules apply when the specified valve is opened exactly once, with changes applied simultaneously to all four tanks. Tank levels are clamped at zero if negative.  

**Unresolved Cases:**  
- **EQUAL comparisons** for all valves are untested, as the trajectory does not include such scenarios.  
- **LOW cases** for V1 and V2, and **LOW/LOW cases** for V3, are inferred but not directly validated by the given data.  

**Evidence:**  
Trajectory H03 confirms the HIGH cases for V1, V2, and V3, and the LOW case for V2. Other cases are inferred via symmetry but remain untested.  

**Workflow:**  
1. Determine the comparison state (HIGH, EQUAL, LOW) between the tanks connected to the specified valve.  
2. [reuse skill: valve-comparison-adjustment | when: comparison is known (HIGH/LOW/EQUAL) | provides: deterministic tank adjustments]  
3. Apply adjustments simultaneously to all tanks, clamping negative values to zero.  
4. For unresolved cases (EQUAL, HIGH, or LOW not covered by the shared skill), follow the inferred or untested rules described in this skill.  

**Verification:**  
- Confirm changes are applied simultaneously to all tanks.  
- Clamp negative levels to zero (e.g., if A=0 and V1 is HIGH, A becomes 1).  
- Validate that unresolved cases follow the documented inferred patterns.  

**Constraints / Guardrails:**  
- Only applies to resolved comparison cases (HIGH/LOW/EQUAL with observed patterns) for the shared skill.  
- Unresolved cases (e.g., V1 LOW, V2 HIGH, V3 HIGH) require manual rule application as described.  
- Assumes the specified valve is the only one opened.  
- The shared skill does not handle EQUAL cases for V1, HIGH cases for V2, or HIGH/LOW cases for V3.
