# Predict a Single Valve Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Given four starting levels and a specified valve, predict the resulting levels in [A, B, C, D] order after that valve opens exactly once.

## Possible Strategies
Use the specified valve and its comparison case to select a four-tank change vector. If a verified rule is unavailable, infer the vector from recorded transitions for the same instance, valve, and case. If more than one vector remains possible, check whether the zero floor makes them produce the same result for the requested starting levels.

## Retrieved Lessons
The retrieved skill predict-single-valve-opening-tk01 records these raw change vectors from TK01 trajectories H01–H20. Each vector is in [A, B, C, D] order. Use these values only for TK01.

- **V1:** HIGH → [+1, 0, +1, 0]; EQUAL → [0, +1, 0, 0]; LOW → [−1, +1, −1, 0].
- **V2:** HIGH → [0, +1, 0, +1]; EQUAL → [0, 0, +1, 0]; LOW → [0, −1, +1, −1].
- **V3:** HIGH → [+1, 0, +1, 0]; EQUAL → [0, 0, 0, +1]; LOW → [−1, 0, −1, +1].

Use recorded before/action/after transitions from both successful and budget-exhausted attempts. The reward describes the attempt’s outcome, not the validity of its transitions. A positive starting level reveals the raw change directly; an observed 0 → 0 allows either −1 or 0. For example, TK01’s V2 HIGH observations with C unchanged at 1 distinguish a zero change from a masked decrement at C = 0.

## Execution Checklist
1. Read the four nonnegative integer starting levels in [A, B, C, D] order and identify the specified valve.
2. Compare the assigned tanks using the original levels: V1 compares A to B, V2 compares B to C, and V3 compares C to D. Select HIGH if left > right, EQUAL if left = right, and LOW if left < right. If a supplied case label disagrees, verify the input and use the original levels to classify the case.
3. Select the matching same-instance vector. When inferring it, retain only changes from {−1, 0, +1} that reproduce every matching observation after flooring at zero. If evidence conflicts, recheck the instance, valve, case, and coordinate order.
4. For each tank, compute its result as the maximum of zero and its original level plus its raw change. Apply all four changes simultaneously, once. Do not apply either inactive valve’s rule.
5. Verify all four coordinates. Return the ordered list if the result is unique; if compatible rules produce different lists, state what remains ambiguous rather than guessing.

For the supplied example, V2 compares B = 6 with C = 5, so the case is HIGH. Using the retrieved TK01 V2 HIGH vector, [2, 6, 5, 9] becomes **[2, 7, 5, 10]**.

## Cautions
The assigned pair selects the case but does not limit which tanks can change. Do not assume water is conserved, an EQUAL case is a no-op, or tank levels have an upper cap. Do not transfer rule values across instances or infer missing values from symmetry. Reclassifying after an update would model another opening, not the requested one.

Current observations and environment feedback always override this skill.