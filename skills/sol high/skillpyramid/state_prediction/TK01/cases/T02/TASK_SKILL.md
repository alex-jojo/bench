# Predict a Single Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four levels in [A, B, C, D] order after the specified valve opens exactly once. The valve and its assigned pair’s pre-opening comparison select one fixed four-tank change vector.

## Possible Strategies
Use an established lookup when its rules are confirmed to belong to the current instance. Otherwise, infer the needed rule from recorded transitions for the same valve and comparison. The raw vector need not be fully known if every compatible vector gives the same result for the queried starting levels.

## Retrieved Lessons
The retrieved skill `predict-single-valve-opening-tk01` supplies these raw change vectors for **TK01 only**, all in [A, B, C, D] order:

- V1: HIGH [+1, 0, +1, 0]; EQUAL [0, +1, 0, 0]; LOW [-1, +1, -1, 0].
- V2: HIGH [0, +1, 0, +1]; EQUAL [0, 0, +1, 0]; LOW [0, -1, +1, -1].
- V3: HIGH [+1, 0, +1, 0]; EQUAL [0, 0, 0, +1]; LOW [-1, 0, -1, +1].

For example, TK01’s V1–LOW vector is supported by H06 step 5 and H07 steps 4 and 6. Use observed before/valve/after records from both successful and budget-exhausted attempts: the reward describes goal attainment, not whether the transition is valid.

## Execution Checklist
1. Read the starting levels in [A, B, C, D] order and identify the specified valve. Compare A to B for V1, B to C for V2, or C to D for V3. Classify the original levels as HIGH for left > right, EQUAL for left = right, or LOW for left < right. Check any supplied comparison against those levels.
2. Select evidence for that exact valve and case from the current instance. For each tank, retain only changes from {-1, 0, +1} that satisfy `observed after = max(0, observed before + change)` across all matching records. A positive starting level reveals the raw change; a 0 → 0 observation leaves both -1 and 0 possible. If no change fits, recheck the instance, valve, comparison, and tank order.
3. Apply the compatible changes once to the original levels, flooring each result at zero. If all compatible vectors produce the same four levels, return those levels in [A, B, C, D] order. If they produce different results, identify the unresolved tank changes and the same-instance evidence needed to distinguish them.
4. For V1 with [3, 7, 6, 4], 3 < 7 confirms LOW. If TK01’s rule is confirmed for this instance, adding [-1, +1, -1, 0] gives [2, 8, 5, 4]; no level needs flooring. The comparison alone does not establish that vector.

## Cautions
The assigned pair selects the case but does not limit which tanks can change. Do not assume conservation, symmetry, or that EQUAL means no change. Do not apply an inactive valve’s rule or recompute the case after updating the levels. A matching query or observation ID does not establish that another instance’s lookup applies. An empty action space does not authorize exploratory actions.

Current observations and environment feedback always override this skill.