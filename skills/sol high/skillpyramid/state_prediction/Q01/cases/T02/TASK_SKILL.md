# Predict a Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact front-to-back order of six distinct cards after the specified key press, without spending the submission budget on a probe.

## Possible Strategies
Classify the key’s case from the pre-press queue, then look for evidence from the same instance, key, and case. Prefer a rule supported across different positions of the inspected cards. If plausible rules fit the records but disagree on the current queue, state the uncertainty instead of presenting a guess as verified.

## Retrieved Lessons
The Q01 records support swapping the two blue cards for K2 in the SPLIT case, leaving the other four slots unchanged. The observed blue pairs vary in both halves, ruling out a swap of two fixed slots. The current pair, positions 3 and 6, is covered by the records; positions 1 and 4 are untested.

## Execution Checklist
1. Read the instance ID, chosen key, and six card IDs in front-to-back order. Use the inspection-color map to identify the two cards to locate.
2. Number the slots 1–6 in the pre-press queue. Classify the pair as BOTH_LEFT if both slots are in 1–3, BOTH_RIGHT if both are in 4–6, or SPLIT otherwise. Check this against any stated case.
3. Apply the supported rule to the full card IDs. In Q01, K2 inspects blue. For the queue `G70 G27 B48 R23 R80 B45`, the blue cards are at positions 3 and 6, confirming SPLIT. Swapping those two cards gives `G70 G27 B45 R23 R80 B48`.
4. Verify that every original ID occurs exactly once and that slots 1, 2, 4, and 5 are unchanged. Return the predicted queue in front-to-back order.

## Cautions
The position case selects a rule; it does not establish what that rule does. Do not transfer a rearrangement across keys, cases, or instances without matching evidence. Color order alone cannot verify a prediction: swapping two cards of the same color changes their IDs’ order without changing the color sequence.

Current observations and environment feedback always override this skill.