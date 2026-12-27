

```markdown
# Skill: Valve Delta Rules for Water Tanks

## Supported Rules
1. **V1 (A & B):**
   - **HIGH (A > B):** Delta = [-1, 0, +1, -1]
   - **EQUAL (A = B):** Delta = [-1, 0, 0, 0]
   - **LOW (A < B):** Delta = [-1, 0, +1, 0]

2. **V2 (B & C):**
   - **HIGH (B > C):** Delta = [0, -1, 0, +1]
   - **EQUAL (B = C):** Delta = [0, 0, +1, 0]
   - **LOW (B < C):** Delta = [0, 0, +1, -1]

3. **V3 (C & D):**
   - **HIGH (C > D):** Delta = [0, 0, -1, +1]
   - **EQUAL (C = D):** Delta = [0, 0, +1, 0]
   - **LOW (C < D):** Delta = [0, +1, -1, 0]

## Unresolved Cases
- **V3 in LOW case (e.g., H03):** Observed delta [1, 1, -1, 0] conflicts with [0, +1, -1, 0]. Possible exceptions or additional rules may exist.
- **V2 in HIGH case (e.g., H07):** Observed delta [0, -1, 0, -1] conflicts with [0, -1, 0, +1]. Potential inconsistency in rule application.

## Evidence
- **Trajectory H01:** V3 (EQUAL) → [0, 0, +1, 0]
- **Trajectory H02:** V3 (LOW) → [0, +1, -1, 0]
- **Trajectory H03:** V3 (LOW) → [1, 1, -1, 0] (conflict)
- **Trajectory H04:** V2 (HIGH) → [0, -1, 0, +1]
- **Trajectory H07:** V2 (HIGH) → [0, -1, 0, -1] (conflict)

## Summary
Rules are derived from majority cases, but some trajectories show inconsistencies, suggesting possible exceptions or additional rules. Future analysis should verify these cases for accuracy.
```