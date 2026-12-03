# Predict a Single-Valve Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next state in `[A, B, C, D]` order after the specified valve opens exactly once. Select the rule using the original levels, then apply its four-tank change simultaneously, flooring each result at zero.

## Possible Strategies
Use a verified rule for the current instance when available. Otherwise, infer the rule from recorded before/valve/after transitions for the same instance and comparison case. A prediction can be unique even if the raw rule is not: different changes can produce the same result when a tank starts at zero.

## Retrieved Lessons
The skill `predict-single-valve-opening-tk01` establishes these raw change vectors from trajectories H01–H20. They apply only to TK01, and all vectors are in `[A, B, C, D]` order:

- **V1:** HIGH `[+1, 0, +1, 0]`; EQUAL `[0, +1, 0, 0]`; LOW `[-1, +1, -1, 0]`.
- **V2:** HIGH `[0, +1, 0, +1]`; EQUAL `[0, 0, +1, 0]`; LOW `[0, -1, +1, -1]`.
- **V3:** HIGH `[+1, 0, +1, 0]`; EQUAL `[0, 0, 0, +1]`; LOW `[-1, 0, -1, +1]`.

Positive starting levels reveal raw changes directly. A `0 → 0` observation allows either `-1` or `0`. For example, TK01 trajectory H12 step 6 leaves A at zero under V3/EQUAL, while H12 step 1 leaves a positive A unchanged under the same rule, resolving A’s change to `0`.

## Execution Checklist
1. Read the four original levels and the specified valve. Compare A with B for V1, B with C for V2, or C with D for V3. Use HIGH for left greater than right, EQUAL for a tie, and LOW for left less than right. Check any supplied comparison against the original levels.
2. Select evidence for the exact valve and case in the current instance. Use the TK01 vectors only if the instance is confirmed to be TK01. Include recorded transitions from both successful and budget-exhausted attempts; the reward describes the attempt outcome, not the validity of its transitions.
3. If inferring the rule, start each tank with candidate changes `{-1, 0, +1}`. For every matching record, retain only changes that satisfy `observed after = max(0, observed before + change)` for that tank. If no candidate survives, recheck the instance, valve, comparison, and tank order before using the evidence.
4. Apply each surviving change to the corresponding original level once, with the zero floor. Verify all four coordinates. Return the vector if each coordinate has a unique resulting level; otherwise identify the prediction as underdetermined rather than guessing.
5. As a check, V3 compares C and D in `[3, 8, 2, 2]`, so the case is EQUAL. If TK01 applies, `[0, 0, 0, +1]` gives `[3, 8, 2, 3]`.

## Cautions
The compared pair selects the rule but does not limit which tanks can change. A tie is not necessarily a no-op. Do not infer changes from conservation, symmetry, or a different instance. Do not reclassify after updating the levels, apply the rule more than once, or include changes from inactive valves.

Current observations and environment feedback always override this skill.