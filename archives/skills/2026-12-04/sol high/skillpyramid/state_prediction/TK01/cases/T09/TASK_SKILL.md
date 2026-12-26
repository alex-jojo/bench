# Predict a Single-Valve Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next four tank levels in [A, B, C, D] order after the specified valve opens exactly once. The other valves remain inactive.

## Possible Strategies
Use the specified valve and its comparison case to select one rule. If a verified rule is available for the current instance, apply its four changes. Otherwise, infer the relevant changes from recorded transitions for the same instance, valve, and comparison case. An exact prediction requires a unique resulting level for each tank, even if clipping leaves some raw changes ambiguous.

## Retrieved Lessons
The skill `predict-single-valve-opening-tk01` provides these TK01 change vectors, in [A, B, C, D] order:

- **V1:** HIGH `[+1, 0, +1, 0]`; EQUAL `[0, +1, 0, 0]`; LOW `[-1, +1, -1, 0]`.
- **V2:** HIGH `[0, +1, 0, +1]`; EQUAL `[0, 0, +1, 0]`; LOW `[0, -1, +1, -1]`.
- **V3:** HIGH `[+1, 0, +1, 0]`; EQUAL `[0, 0, 0, +1]`; LOW `[-1, 0, -1, +1]`.

When inferring a rule, retain the raw changes from −1, 0, and +1 that reproduce each observed coordinate after flooring at zero. Intersect those possibilities across matching records. A positive starting level reveals the raw change directly, including a transition from 1 to 0. A transition from 0 to 0 permits both −1 and 0. Use records from successful and budget-exhausted attempts alike; the observed transitions, not the reward, establish the rule.

## Execution Checklist
1. Confirm that the input gives four nonnegative integer levels in [A, B, C, D] order and specifies one valve.
2. Compare the valve’s assigned pair using the original levels: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Classify the case as HIGH if left > right, EQUAL if left = right, or LOW if left < right. Check any supplied comparison label against those levels.
3. Select the verified rule for that instance, valve, and case, or use the matching transition records to determine the possible raw changes.
4. Compute each resulting level as `max(0, before level + raw change)`. Apply the changes once, simultaneously, without recomputing the comparison. Check all four coordinates. For T09, V2 compares B = 2 with C = 5, so the case is LOW. Using the TK01 V2 LOW rule, `[9, 2, 5, 4]` becomes `[9, 1, 6, 3]`.
5. Return one exact [A, B, C, D] vector if every resulting coordinate is determined. If matching evidence conflicts or allows different resulting levels, identify the conflict or missing evidence instead of guessing.

## Cautions
Do not transfer the TK01 vectors to a different instance without supporting evidence. The assigned pair selects the comparison case but does not restrict which tanks may change. Do not assume conservation of water, an upper level cap, or that EQUAL means no change. With no action space supplied, rely on the available observations and rules rather than assuming additional probes are possible.

Current observations and environment feedback always override this skill.