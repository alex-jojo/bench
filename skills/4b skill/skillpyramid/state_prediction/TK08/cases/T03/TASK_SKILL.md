# Valve Comparison Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to four tanks based on comparison between assigned tanks of a specified valve. Each valve's effect depends on the relationship (HIGH, EQUAL, LOW) between its controlled tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the left tank to the right tank (HIGH if left > right, EQUAL if equal, LOW if left < right).
3. Apply the fixed delta vector for the valve and comparison case to all four tanks.
4. Clamp tank levels to zero if negative.
5. Return updated levels [A, B, C, D].

## Retrieved Lessons
- **V2 (B & C) in EQUAL case**: Delta vector `[-1, -1, 0, 0]` (A and B decrease by 1, C and D unchanged). Confirmed by trajectory steps 1–3, 6, and 8.
- **V2 (B & C) in LOW case**: Delta vector `[0, -1, 0, 0]` (B decreases by 1, others unchanged). Confirmed by step 7.
- **V2 (B & C) in HIGH case**: No data in the trajectory, but inferred rules may vary.

## Execution Checklist
1. **Identify valve**: Confirm action is "V2" (assigned to B and C).
2. **Determine comparison case**: Compare B (1) and C (1) → EQUAL.
3. **Retrieve delta vector**: Use `[-1, -1, 0, 0]` for V2 in EQUAL case.
4. **Apply delta to all tanks**:
   - A: max(0, 4 + (-1)) = 3
   - B: max(0, 1 + (-1)) = 0
   - C: max(0, 1 + 0) = 1
   - D: max(0, 9 + 0) = 9
5. **Output final levels**: [3, 0, 1, 9].

## Cautions
- Only use delta vectors confirmed by trajectory data (e.g., V2 EQUAL case).
- Clamp negative values to zero after applying deltas.
- Unresolved cases (e.g., V2 HIGH) may require additional evidence.
- Always verify delta vectors match observed patterns in lower-level skills.