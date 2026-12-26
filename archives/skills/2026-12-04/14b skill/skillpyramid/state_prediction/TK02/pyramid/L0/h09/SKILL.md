---
name: state-prediction-tk02-h09
description: |
  Skill: Valve Effect Patterns from Trajectory H09
---

### Skill: Valve Effect Patterns from Trajectory H09

**Supported Rules:**
1. **V1 (A-B comparison):**
   - **EQUAL**: A increases by +1, D decreases by -1 (observed in step 1 of H09).
   - **HIGH (A > B)**: A decreases by -1, C decreases by -1, D increases by +1 (observed in step 3 of H09).
   - **LOW (A < B)**: A increases by +1 (observed in step 7 of H09).

2. **V2 (B-C comparison):**
   - **LOW (B < C)**: A decreases by -1, B increases by +1, D increases by +1 (observed in steps 4 and 6 of H09).

3. **V3 (C-D comparison):**
   - **HIGH (C > D)**: C increases by +1 (observed in steps 2 and 8 of H09).

**Applicability:**  
These rules apply when the valve is opened under the specific comparison conditions observed in trajectory H09. For example, V1’s effect on A and B depends on their relative levels (EQUAL, HIGH, LOW), while V2 and V3’s effects are tied to their assigned tank comparisons (LOW for V2, HIGH for V3).

**Unresolved Cases:**  
- V2’s effects for **EQUAL** (B = C) or **HIGH** (B > C) are untested.  
- V3’s effects for **EQUAL** (C = D) or **LOW** (C < D) are untested.  

**Evidence:**  
Trajectory H09 confirms the above patterns. Other possibilities remain unverified and require further observation.
