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
- **V1 (A/B) in HIGH (A > B):** Delta [0, +1, 0, 0] (A unchanged, B increases by 1). Confirmed by trajectory steps (e.g., step 4).
- **V1 (A/B) in LOW (A < B):** Delta [0, -1, 0, +1] (B decreases by 1, D increases by 1). Confirmed by trajectory steps (e.g., step 7).
- **V1 (A/B) in EQUAL (A = B):** Delta [+1, -1, -1, 0] (A increases by 1, B and C decrease by 1). Unconfirmed but inferred from pattern.

## Execution Checklist
1. **Identify Valve:** Confirm the specified valve is V1.
2. **Compare Tanks:** Check A (7) vs B (5). Since A > B, comparison case is HIGH.
3. **Retrieve Delta:** Use V1's HIGH case delta [0, +1, 0, 0].
4. **Apply Delta:** 
   - A: 7 + 0 = 7
   - B: 5 + 1 = 6
   - C: 7 + 0 = 7
   - D: 6 + 0 = 6
5. **Clamp Values:** All values are non-negative, so no changes needed.

## Cautions
- Assumes accessible rule table for delta vectors.
- Requires accurate comparison between valve-assigned tanks.
- Unresolved cases (e.g., V1 EQUAL) may require further evidence.
- Trajectory data confirms V1 HIGH case but not other cases.

Current observations and environment feedback always override this skill.