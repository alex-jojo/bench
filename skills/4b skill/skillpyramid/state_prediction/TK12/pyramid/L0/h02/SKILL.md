---
name: state-prediction-tk12-h02
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Rules:**
1. **V1 (A & B):**
   - **EQUAL** (A = B): Δ = [-1, 0, 0, 0]  
     *Example:* Initial [7,7,6,9] → [6,7,6,9].
   - **HIGH/LOW** (A ≠ B): Δ = [-1, 0, +1, -1]  
     *Example:* [8,7,5,8] → [7,7,6,7].

2. **V3 (C & D):**
   - **LOW** (C < D): Δ = [+1, +1, -1, 0]  
     *Example:* [6,7,6,9] → [7,8,5,9].
   - **EQUAL** (C = D): Δ = [0, 0, +1, 0]  
     *Example:* [8,6,6,6] → [8,6,7,6].

3. **V2 (B & C):**
   - **HIGH** (B > C): Δ = [+1, -1, 0, -1]  
     *Example:* [7,8,5,9] → [8,7,5,8].

**Unresolved Cases:**
- **V2** when B & C are **EQUAL** or **LOW** (no data).
- **V3** when C & D are **HIGH** (C > D) (no data).
- **V1** behavior for **HIGH/LOW** is consistent, but this pattern is untested for other scenarios.

**Observations:**
- Trajectory H02 successfully reaches the goal [8,6,7,6] via the derived rules.
- All changes are applied simultaneously, with tank levels clamped to ≥0.
- The skill is based on observed steps; untested cases remain open.
```
