# Predict a Single Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given four starting levels and one specified valve, predict the four levels after that valve opens exactly once.

## Possible Strategies
Classify the specified valve using its assigned pair in the original state. If the instance has a verified rule for that valve and comparison, use it. Otherwise, infer the rule from matching before-and-after transitions from the same instance. Apply the resulting change to all four tanks simultaneously, with a floor of zero.

## Retrieved Lessons
The retrieved skill `predict-single-valve-opening-tk01` establishes these raw changes from trajectories H01–H20. All vectors are in [A, B, C, D] order and apply only to TK01.

- V1: HIGH → [+1, 0, +1, 0]; EQUAL → [0, +1, 0, 0]; LOW → [−1, +1, −1, 0].
- V2: HIGH → [0, +1, 0, +1]; EQUAL → [0, 0, +1, 0]; LOW → [0, −1, +1, −1].
- V3: HIGH → [+1, 0, +1, 0]; EQUAL → [0, 0, 0, +1]; LOW → [−1, 0, −1, +1].

Use recorded transitions from both successful and budget-exhausted attempts. Reward describes the attempt outcome; the recorded before and after levels provide the transition evidence.

## Execution Checklist
1. Read the starting levels in [A, B, C, D] order and identify the specified valve. Using only the starting levels, compare A to B for V1, B to C for V2, or C to D for V3. The case is HIGH if the left level is greater, EQUAL if they match, and LOW if the left level is smaller. Check any supplied comparison against these levels.
2. Select the change for the same instance, valve, and case. If the rule is not established, start with possible changes of −1, 0, and +1 for each tank. For every matching recorded transition, retain only the changes that reproduce the observed after level when added to the before level and floored at zero. If no candidate survives, recheck the records, tank order, and case.
3. For each tank, add its selected change to its original level and replace any negative result with zero. If several changes remain possible, check whether they all produce the same after level for this input. If they do not, identify the unresolved rule or tank rather than guessing.
4. Verify that only the specified valve's rule was applied, exactly once, and return four nonnegative integers in [A, B, C, D] order. For [6, 4, 3, 8] with V3, C = 3 is less than D = 8, so the case is LOW. If TK01 is confirmed, the predicted levels are [5, 4, 2, 9].

## Cautions
The assigned pair selects the case; it does not limit which tanks can change. Do not assume conservation of water, symmetry, or that EQUAL leaves the state unchanged. Do not reclassify after the update or apply a rule for an inactive valve. A recorded 0 → 0 can hide either a decrement or no change; a positive starting level reveals the raw change. Do not transfer TK01 vectors to another or unidentified instance without supporting evidence.

Current observations and environment feedback always override this skill.