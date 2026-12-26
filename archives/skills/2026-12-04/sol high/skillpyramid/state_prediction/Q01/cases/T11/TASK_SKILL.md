# Predict a Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact front-to-back order of six distinct card IDs after one specified key press, without performing the press.

## Possible Strategies
Use the inspected color to select the case, then use transition evidence from the same instance, key, and case to determine the rearrangement. Prefer evidence that covers the inspected cards’ actual positions. When comparing recorded before-and-after queues, track each card by its full ID to distinguish a swap from a move that preserves the order of the other cards.

## Retrieved Lessons
The recorded Q01 transitions summarized in `q01-queue-state-prediction-by-key-and-case` support the following rules and limits. Positions refer to the queue before the press.

- **K1 (red):** In `BOTH_LEFT`, swap the reds; all three left-half pairs were observed. In `BOTH_RIGHT`, move slot 4 to the back for pairs (4,5) and (4,6). Pair (5,6) is untested, so moving slot 4 and moving the earlier red are competing interpretations there. In `SPLIT`, the evidence supports moving the right-half red to the front; moves from slots 4, 5, and 6 were observed.
- **K2 (blue):** In `BOTH_LEFT`, move the later blue to the back for pairs (1,2) and (2,3); pair (1,3) is untested. In `BOTH_RIGHT`, move slot 4 to the front for pairs (4,5) and (4,6); at the untested pair (5,6), this differs from moving the earlier blue. In `SPLIT`, swap the blues; every split pair except (1,4) was observed.
- **K3 (green):** In `BOTH_LEFT`, move slot 1 to the back for pairs (1,2) and (1,3). At the untested pair (2,3), this differs from moving the earlier green. In `BOTH_RIGHT`, swap the greens; all three right-half pairs were observed. In `SPLIT`, move the right-half green to the back, preserving the order of the other five cards. Right slots 4 and 5 were each observed with every possible left slot. A green already in slot 6 would leave the queue unchanged under this rule, but that layout was not observed.

## Execution Checklist
1. Read the instance ID, current queue, chosen key, inspection-color map, and prediction budget. Locate both inspected cards in the current order. Use `BOTH_LEFT` if both are in slots 1–3, `BOTH_RIGHT` if both are in slots 4–6, and `SPLIT` otherwise. Check the supplied case label against the positions.
2. Match the instance, key, case, and inspected pair to the evidence. If plausible rearrangements disagree on an untested layout, distinguish the competing predictions from a confirmed result.
3. Apply the supported rearrangement to the full card IDs. For the supplied Q01 example, K3 inspects the greens at slots 3 and 5, so the case is `SPLIT`. Move G56 from slot 5 to the back. The old slot order becomes 1, 2, 3, 4, 6, 5, yielding **R3 B10 G18 R17 B46 G56**.
4. Verify that the prediction contains each original card ID exactly once. For a move, check that the other five IDs retain their relative order; for a swap, check that all other slots stay fixed. Return the exact queue in the requested format. If the evidence does not determine one order, state that limitation rather than presenting a guess as confirmed.

## Cautions
A case label selects a rule but does not reveal it. Do not infer that every rule is a fixed slot permutation, swap the inspected cards by default, or transfer a Q01 rule to another instance without evidence. Card suffixes do not affect behavior, but they matter when checking the exact output. This prediction task exposes no executable actions; verify the result from the evidence before using the single submission.

Current observations and environment feedback always override this skill.