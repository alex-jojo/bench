# Predict a Single Valve Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next levels in [A, B, C, D] order after the specified valve opens exactly once. The other valves remain inactive.

## Possible Strategies
Key each transition rule by the selected valve and the comparison of its assigned tanks in the original state. Use a verified rule for the current instance when available. Otherwise, group same-instance observations by valve and comparison, and retain the raw changes consistent with each group.

## Retrieved Lessons
The retrieved skill predict-single-valve-opening-tk01 gives these raw changes in [A, B, C, D] order. Use them only when the current instance is confirmed to be TK01:

- **V1:** HIGH [+1, 0, +1, 0]; EQUAL [0, +1, 0, 0]; LOW [−1, +1, −1, 0].
- **V2:** HIGH [0, +1, 0, +1]; EQUAL [0, 0, +1, 0]; LOW [0, −1, +1, −1].
- **V3:** HIGH [+1, 0, +1, 0]; EQUAL [0, 0, 0, +1]; LOW [−1, 0, −1, +1].

A positive starting level reveals the raw change, including when it drops from 1 to 0. A transition from 0 to 0 allows either −1 or 0. For example, TK01’s H10 steps 5–6 leave C at zero for V2/HIGH, but H11 steps 4–5 leave C unchanged at 1, establishing a raw change of 0. Use before/action/after observations from both successful and budget-exhausted attempts; the reward describes the attempt outcome, not the validity of its transitions.

## Execution Checklist
1. Confirm the four starting levels and the specified valve. Compare A with B for V1, B with C for V2, or C with D for V3. From the original levels, classify the case as HIGH if left > right, EQUAL if left = right, or LOW if left < right.
2. Select the matching verified rule. If inferring it from observations, start with −1, 0, and +1 as candidates for each tank. Keep a candidate only if adding it to the observed starting level and flooring at zero reproduces the observed next level in every matching transition. If no candidate survives, recheck the instance, valve, comparison, and tank order.
3. Apply the selected changes once and simultaneously. For each tank, the next level is the greater of zero and its starting level plus its raw change. Do not reclassify after the update.
4. Check all four coordinates. Return the exact [A, B, C, D] result if all surviving candidates give the same next levels, even if the zero floor hides a raw change. Otherwise, identify which coordinates need more evidence.
5. For [4, 8, 3, 7] with V2, B = 8 exceeds C = 3, so the case is HIGH. If TK01 applies, [0, +1, 0, +1] gives **[4, 9, 3, 8]**. If the instance is not confirmed, verify the V2/HIGH rule with same-instance evidence before treating that prediction as exact.

## Cautions
The compared pair selects the case; it does not limit which tanks can change. Do not assume conservation, symmetry, an upper cap, or that EQUAL means no change. A tie on an inactive valve does not establish its EQUAL rule. Do not transfer numerical rules across instances merely because the valve labels or starting levels match.

Current observations and environment feedback always override this skill.