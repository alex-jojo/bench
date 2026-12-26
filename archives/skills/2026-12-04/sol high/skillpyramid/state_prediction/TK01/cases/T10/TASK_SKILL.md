# Predict a Four-Tank Valve Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next levels in [A, B, C, D] order after exactly one opening of the specified valve. Use the starting levels to select the comparison case and same-instance evidence to determine the changes.

## Possible Strategies
Use a known change vector when its valve, comparison, and instance match the query. Otherwise, narrow the possible vectors using recorded transitions from the same instance. A unique prediction is possible even when the raw vector is ambiguous: different raw changes can produce the same result at zero.

## Retrieved Lessons
The retrieved skill predict-single-valve-opening-tk01 gives these trajectory-derived raw changes for TK01 only. All vectors are in [A, B, C, D] order:

- V1: HIGH [+1, 0, +1, 0]; EQUAL [0, +1, 0, 0]; LOW [-1, +1, -1, 0].
- V2: HIGH [0, +1, 0, +1]; EQUAL [0, 0, +1, 0]; LOW [0, -1, +1, -1].
- V3: HIGH [+1, 0, +1, 0]; EQUAL [0, 0, 0, +1]; LOW [-1, 0, -1, +1].

A positive starting level reveals the raw change directly, including a 1-to-0 decrement. A 0-to-0 transition permits either -1 or 0. Intersect evidence across transitions for the same valve and comparison rather than treating a clipped decrement as proof of no change. Transitions from both goal-reaching and budget-exhausted attempts count; the reward alone does not identify a change.

## Execution Checklist
1. Read the starting levels in [A, B, C, D] order. V1 compares A with B, V2 compares B with C, and V3 compares C with D. Classify the original pair as HIGH if left > right, EQUAL if left = right, or LOW if left < right. For V1 at [0, 1, 5, 8], A < B, so the case is LOW.
2. Confirm that the retrieved rule applies to the current instance before using it. If that link is unverified, use same-instance observations for the selected valve and comparison. For each tank, start with the candidate changes -1, 0, and +1, and retain only those that reproduce every observed result for that tank after applying the zero floor. If no candidate survives, recheck the instance, comparison, and recorded levels.
3. For each tank, add its candidate change to its original level and replace a negative sum with zero. Apply all four changes simultaneously and only once. If TK01's V1 LOW rule applies to the example, the resulting levels are [0, 2, 4, 8].
4. Return the four levels in order if each tank has exactly one possible resulting level. Otherwise, identify which levels remain undetermined rather than presenting a guess as verified.

## Cautions
The observation ID T10 and a matching valve and comparison do not by themselves establish that this is TK01. Do not borrow vectors across instances or assume symmetry, water conservation, or a no-op for EQUAL. The assigned pair selects the case but does not limit which tanks can change. Do not apply an inactive valve's rule, reclassify after updating, or impose an upper cap.

Current observations and environment feedback always override this skill.