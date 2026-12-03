---
name: state-prediction-tk12-h13
description: |
  Skill: Valve Effects from Observed Trajectory with Reused Adjustment Logic
---

### Skill: Valve Effects from Observed Trajectory

**Supported Rules:**
1. **Valve V3 (C & D):**  
   - [reuse skill: adjust-left-tank-by-comparison | when: C > D | provides: decrease left tank]  
   - [reuse skill: adjust-left-tank-by-comparison | when: C < D | provides: increase left tank]  
   - *Example:* Trajectory H13's steps 1, 2, 5, and 4 confirm this pattern.

2. **Valve V1 (A & B):**  
   - [reuse skill: adjust-left-tank-by-comparison | when: A > B | provides: decrease left tank]  
   - [reuse skill: adjust-left-tank-by-comparison | when: A < B | provides: increase left tank]  
   - *Example:* Steps 3 and 6 demonstrate this behavior.  
   - **HIGH (A > B):** Untested; no observed cases.

3. **Valve V2 (B & C):**  
   - *Unobserved:* No steps involve V2, so its rules are unresolved.

**Applicability:**  
- Rules for V3 and V1 are validated by the trajectory.  
- V2's effects and V1's HIGH case remain untested.  
- All changes occur simultaneously, and levels are clamped to ≥0.  

**Unresolved Cases:**  
- **V2's behavior** (B & C) is unknown.  
- **V1's HIGH (A > B)** case lacks evidence.  
- **Edge cases** (e.g., tank levels ≤0 after changes) are not explicitly addressed in the data.  

**Evidence Cited:**  
- Trajectory H13's steps 1–6 provide direct observations for V3 and V1.  
- No steps involve V2, so its rules are not inferred.
