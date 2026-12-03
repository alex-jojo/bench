# Predict a Single Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Predict the next state in `[A, B, C, D]` order after the specified valve opens exactly once. The other valves remain inactive.

## Possible Strategies

Select the rule using the starting levels: V1 compares A with B, V2 compares B with C, and V3 compares C with D. The case is HIGH if the left level is greater, EQUAL if the levels match, and LOW if the left level is smaller.

Use a verified rule for the current instance if available. Otherwise, infer each tank’s set of possible raw changes from recorded transitions in the same valve and comparison case. The comparison selects the rule; it does not restrict which tanks the rule can change.

## Retrieved Lessons

The `predict-single-valve-opening-tk01` skill records these raw change vectors, in `[A, B, C, D]` order, from TK01 trajectories H01–H20:

- **V1:** HIGH `[+1, 0, +1, 0]`; EQUAL `[0, +1, 0, 0]`; LOW `[-1, +1, -1, 0]`.
- **V2:** HIGH `[0, +1, 0, +1]`; EQUAL `[0, 0, +1, 0]`; LOW `[0, -1, +1, -1]`.
- **V3:** HIGH `[+1, 0, +1, 0]`; EQUAL `[0, 0, 0, +1]`; LOW `[-1, 0, -1, +1]`.

These vectors are established for TK01 only. In particular, H02 steps 4 and 6 show that B and D stay unchanged from positive levels in V1 HIGH, confirming their raw changes are zero. Transitions where those tanks stayed at zero could not establish that on their own. Use recorded transitions from both goal-reaching and budget-exhausted attempts; the reward describes the attempt’s outcome, not the validity of its transitions.

## Execution Checklist

1. Read the four starting levels and the specified valve. Recompute the case from the original levels and check it against any supplied label.
2. For each tank, start with possible raw changes `{-1, 0, +1}` unless a verified same-instance rule already fixes them. For each matching recorded transition, retain only changes that satisfy `observed_after = max(0, observed_before + change)`. A positive starting level exposes the raw change, including `1 → 0` as `-1`. A `0 → 0` observation leaves both `-1` and `0` possible. If no change survives, recheck the record, case classification, and instance before drawing a conclusion.
3. For each tank, compute `max(0, before + change)` using its original level. Apply the rule once across all four tanks, without reclassifying or applying another valve’s rule. If different surviving raw changes yield the same level, that tank’s output is still resolved.
4. Return one four-integer array in `[A, B, C, D]` order if all four outputs are uniquely determined. Otherwise, identify what remains unresolved. For `[10, 6, 4, 8]` with V1, `10 > 6` selects HIGH. The TK01 rule gives `[11, 6, 5, 8]`; treat this as conditional unless TK01 is confirmed or current-instance evidence establishes the same result.

## Cautions

Do not assume water conservation, symmetry across cases, or that EQUAL leaves everything unchanged. A tie for an inactive valve provides no evidence for that valve’s EQUAL rule. Apply only the zero floor; there is no upper cap. A matching starting state, valve, or case label does not establish that a rule transfers between instances.

Current observations and environment feedback always override this skill.