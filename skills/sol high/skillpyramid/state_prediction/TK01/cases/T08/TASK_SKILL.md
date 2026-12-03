# Predict a Single Valve Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four resulting levels in [A, B, C, D] order after the specified valve opens exactly once.

## Possible Strategies
Classify the opening from the original levels: V1 compares A to B, V2 compares B to C, and V3 compares C to D. The case is HIGH if the left level is greater, EQUAL if they match, and LOW if the left level is smaller. Use the valve and case together to select a change vector established for the current instance. If no verified lookup applies, infer the vector from matching before/action/after records.

## Retrieved Lessons
The retrieved skill `predict-single-valve-opening-tk01` establishes these raw change vectors from TK01 trajectories H01–H20. Each vector is in [A, B, C, D] order. Use this lookup only when the current instance is confirmed to use the TK01 rules.

- V1: HIGH [+1, 0, +1, 0]; EQUAL [0, +1, 0, 0]; LOW [-1, +1, -1, 0].
- V2: HIGH [0, +1, 0, +1]; EQUAL [0, 0, +1, 0]; LOW [0, -1, +1, -1].
- V3: HIGH [+1, 0, +1, 0]; EQUAL [0, 0, 0, +1]; LOW [-1, 0, -1, +1].

Use transitions from both successful and budget-exhausted attempts. The reward describes the attempt's outcome; the before/action/after records establish the changes.

## Execution Checklist
1. Read the specified valve and all four starting levels. Recompute the comparison from its assigned pair before any change, even if the task supplies a case label.
2. Select the verified same-instance vector. When inferring it from records, keep only changes in {-1, 0, +1} that reproduce each matching observation after clamping at zero. Intersect the possibilities per tank across records. A positive starting level exposes the raw change, including 1 → 0; 0 → 0 allows either -1 or 0.
3. For each tank, add its candidate change to its original level and take the maximum of the sum and zero. Apply the vector once and simultaneously. For example, V3 on [5, 3, 7, 7] is EQUAL; if the TK01 rules apply, the result is [5, 3, 7, 8].
4. Verify all four coordinates and their order. Give one four-level result if all supported changes yield the same state, even if clamping leaves some raw changes unresolved. Otherwise identify the missing or conflicting evidence rather than guessing.

## Cautions
A matching comparison or starting state does not establish that rules transfer between instances. The assigned pair selects the case but does not limit which tanks can change. EQUAL need not be a no-op, and total water need not be conserved. Do not apply the inactive valves' rules or classify the opening again after updating the levels.

Current observations and environment feedback always override this skill.