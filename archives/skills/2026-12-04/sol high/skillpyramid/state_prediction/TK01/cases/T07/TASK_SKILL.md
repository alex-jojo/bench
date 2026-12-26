# Predict a Single Valve Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four tank levels in [A, B, C, D] order after the specified valve opens exactly once.

## Possible Strategies
Classify the opening using the specified valve and the original water levels. Use the matching same-instance rule if known. Otherwise, use recorded transitions for that valve and comparison case to narrow the possible changes. A unique prediction does not require a unique raw change vector if all remaining vectors produce the same result after clipping.

## Retrieved Lessons
The retrieved skill predict-single-valve-opening-tk01 supplies these TK01 raw change vectors in [A, B, C, D] order, established from trajectories H01–H20:

- **V1:** HIGH → [+1, 0, +1, 0]; EQUAL → [0, +1, 0, 0]; LOW → [-1, +1, -1, 0].
- **V2:** HIGH → [0, +1, 0, +1]; EQUAL → [0, 0, +1, 0]; LOW → [0, -1, +1, -1].
- **V3:** HIGH → [+1, 0, +1, 0]; EQUAL → [0, 0, 0, +1]; LOW → [-1, 0, -1, +1].

Both goal-reaching and budget-exhausted attempts provide transition evidence. Use the recorded before state, valve, and after state; the attempt reward does not establish or invalidate a change.

## Execution Checklist
1. Read the four starting levels and the specified valve. Compare A to B for V1, B to C for V2, or C to D for V3. Classify the original levels as HIGH if left > right, EQUAL if left = right, or LOW if left < right.
2. Select the matching rule for the current instance. If inferring it from observations, start with possible changes of -1, 0, and +1 for each tank. For each recorded transition in the matching case, retain only changes for which `max(0, before + change)` equals the observed after level. A positive starting level exposes the raw change; 0 → 0 permits both -1 and 0.
3. Apply the selected or remaining changes once, simultaneously, to the original four levels, flooring each result at zero. For the supplied V1 case, [6, 6, 4, 7] is EQUAL because A = B. The retrieved TK01 V1/EQUAL vector raises only B, yielding [6, 7, 4, 7].
4. Check all four coordinates and their order. Return the four nonnegative integers if the evidence determines one after-state. Otherwise, identify the missing, conflicting, or ambiguous evidence rather than guessing.

## Cautions
Do not transfer TK01 vectors to another instance without supporting evidence. The assigned pair selects the comparison case; it does not limit which tanks can change. Do not assume conservation, treat EQUAL as a no-op, apply inactive valves’ rules, or reclassify after updating the levels. There is no upper cap.

Current observations and environment feedback always override this skill.