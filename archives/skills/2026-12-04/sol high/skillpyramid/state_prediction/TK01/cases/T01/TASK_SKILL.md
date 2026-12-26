# Predict a Single Valve Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four resulting levels in [A, B, C, D] order after the specified valve opens exactly once.

## Possible Strategies
Use a verified rule for the current instance. If the matching rule is not known, infer it from recorded transitions for the same valve and comparison case. A prediction is justified if every change still consistent with the evidence gives the same result for the current starting levels.

## Retrieved Lessons
The retrieved skill `predict-single-valve-opening-tk01` provides nine TK01 change vectors established from trajectories H01–H20. All vectors are in [A, B, C, D] order:

- **V1 (A versus B):** HIGH `[+1, 0, +1, 0]`; EQUAL `[0, +1, 0, 0]`; LOW `[-1, +1, -1, 0]`.
- **V2 (B versus C):** HIGH `[0, +1, 0, +1]`; EQUAL `[0, 0, +1, 0]`; LOW `[0, -1, +1, -1]`.
- **V3 (C versus D):** HIGH `[+1, 0, +1, 0]`; EQUAL `[0, 0, 0, +1]`; LOW `[-1, 0, -1, +1]`.

For example, H03 step 1 records V2 changing `[5, 6, 6, 3]` to `[5, 6, 7, 3]`. B and C start equal, and all four starting levels are positive, so this record exposes every component of the V2/EQUAL change.

## Execution Checklist
1. Read the four starting levels and the specified valve. Compare that valve’s left and right tanks in the starting state: HIGH means left > right, EQUAL means left = right, and LOW means left < right. Verify any supplied comparison label against the levels.
2. Select the matching same-instance vector. If inferring it from records, classify each record using its own starting levels and valve. For each tank, retain only changes in {-1, 0, +1} that reproduce every matching observation after flooring at zero. If no change fits, recheck the records and their instance and case labels.
3. Apply the selected change once to each original level: `after[i] = max(0, before[i] + change[i])`. Do not recompute the comparison after updating any tank.
4. Verify all four results and return them in [A, B, C, D] order. If remaining candidates produce different results, identify the unresolved tank or missing evidence rather than guessing.

For the supplied T01 query, V2 compares B = 4 with C = 4. The TK01 EQUAL vector adds one to C only, yielding `[7, 4, 5, 6]`.

## Cautions
- The lookup vectors are specific to TK01. Do not transfer them to another instance or infer missing rules by symmetry.
- The assigned pair selects the comparison case; it does not limit which tanks can change. Do not apply either inactive valve’s rule or assume that EQUAL means no change or that total water is conserved.
- A positive starting level exposes the raw change, including `1 → 0`. At zero, `0 → 0` is consistent with both `-1` and `0`; it does not establish either one by itself.
- Use recorded transitions from both successful and budget-exhausted attempts. Reward describes the attempt outcome, not the validity of its observed transitions.

Current observations and environment feedback always override this skill.