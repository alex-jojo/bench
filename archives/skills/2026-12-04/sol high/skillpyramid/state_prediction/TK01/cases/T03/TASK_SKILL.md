# Predict a Single Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four resulting levels in [A, B, C, D] order after the specified valve opens exactly once. If the evidence does not determine a unique result, identify what is missing.

## Possible Strategies
Group recorded transitions by instance, valve, and comparison case. Use only the matching group to infer the four raw changes. If some changes remain ambiguous, check whether applying the zero floor makes all remaining candidates yield the same result.

## Retrieved Lessons
The TK01 reference organizes evidence into nine valve/comparison cases. A transition from a positive level reveals the raw change directly, including 1 → 0. A transition from 0 → 0 permits either −1 or 0; a matching observation with a positive starting level can resolve that ambiguity. Use recorded transitions from both successful and budget-exhausted attempts: the reward describes the attempt outcome, not the validity of the transition.

The TK01 reference establishes [+1, 0, +1, 0] for V3/HIGH in TK01. Use that vector only if the current instance is confirmed to use TK01's rules.

## Execution Checklist
1. Read the four starting levels and the specified valve. Compare A to B for V1, B to C for V2, or C to D for V3, using the original levels. Classify left greater than right as HIGH, equal levels as EQUAL, and left less than right as LOW. In the supplied observation, V3 compares C = 6 to D = 2, so the case is HIGH.
2. For each tank, retain the values from {−1, 0, +1} that reproduce every supplied transition for the same instance, valve, and case: after = max(0, before + change). If no candidate survives for a tank, recheck instance identity, tank order, and case classification.
3. Apply the remaining changes once and simultaneously to the query levels, flooring each result at zero. Verify all four positions and return one ordered result only if all surviving candidates yield it.
4. For the supplied query, the TK01 vector would yield [6, 7, 7, 2]. No matching current-instance transition or confirmation of TK01 identity is supplied, so this is a conditional result, not a verified prediction. The action space is empty; use only the supplied evidence.

## Cautions
The assigned pair selects the case but does not limit which tanks can change. Do not assume conservation, symmetry, or that EQUAL means no change. Do not apply an inactive valve's rule, reclassify after the update, or transfer vectors between unverified instances.

Current observations and environment feedback always override this skill.