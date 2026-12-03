# Queue Transition by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next front-to-back order of six distinct cards for a specified key. Distinguish a verified position case from a rearrangement that is only a hypothesis.

## Possible Strategies
Classify the case from the queue before the press. Then look up the matching key and case in the current instance’s evidence, checking whether the exact pair of inspected positions has been observed. If multiple rules fit the records, apply each to the current layout. If their outputs differ, state the competing predictions and the assumption behind each rather than treating either as confirmed.

## Retrieved Lessons
The Q01 transition records support the following operations. Positions refer to the queue before the press. A swap fixes all other positions; moving one card preserves the relative order of the others.

- **K1 (red):** For BOTH_LEFT, swap the reds; all three pairs were observed. For BOTH_RIGHT, moving slot 4 to the back fits pairs (4,5) and (4,6); rotating the right half left and moving the earlier red to the back disagree at the untested pair (5,6). For SPLIT, moving the right-half red to the front fits observations from right slots 4, 5, and 6.
- **K2 (blue):** For BOTH_LEFT, moving the later blue to the back fits pairs (1,2) and (2,3); pair (1,3) is untested. For BOTH_RIGHT, moving slot 4 to the front fits pairs (4,5) and (4,6); using the earlier blue instead gives a different result at the untested pair (5,6). For SPLIT, swapping the blues fits every recorded pair; pair (1,4) is untested.
- **K3 (green):** For BOTH_LEFT, records H03, H04, H09, H13, H16, and H19 put the old slots in order 2,3,4,5,6,1 with green pairs (1,2) or (1,3). Both a full left rotation and moving the earlier green to the back fit those records. They disagree at the untested pair (2,3). For BOTH_RIGHT, swap the greens; all three pairs were observed. For SPLIT, moving the right-half green to the back fits observations from slots 4 and 5; it predicts no change from slot 6, which is untested.

## Execution Checklist
1. Read the instance, specified key, and exact six card IDs in front-to-back order. Use the color prefix to identify the inspected cards and retain the full IDs in the prediction.
2. Locate both cards of the inspected color. Classify them as BOTH_LEFT if both are in slots 1–3, BOTH_RIGHT if both are in slots 4–6, or SPLIT if one is in each half. Recompute the case from the current queue for each new prediction.
3. Check the evidence for that key, case, and position pair. In T03, K3 inspects G, and G35 and G19 occupy slots 2 and 3. BOTH_LEFT is confirmed, but the two evidence-compatible rules give different results:
   - Full left rotation: G35 G19 R42 R52 B50 B41.
   - Move the earlier green to the back: B41 G19 R42 R52 B50 G35.
   - The supplied records do not determine which result is correct.
4. Verify that each proposed order contains every original ID exactly once and preserves the relative order required by its rule. For a single-submission task, distinguish the confirmed case from any assumption needed to give one exact order.

## Cautions
A consistent rule for a key and case need not be a fixed permutation of slots; it can depend on where the inspected cards sit. Do not infer behavior from card digits, transfer a rule from another key, case, or instance, or assume an untested layout is unchanged. If a later observation supplies the actual result, compare all six IDs in order and revise the hypothesis for that key and case if needed. A color-only match is insufficient, and an unchanged press still costs one action. The empty action space provides no way to test a hypothesis by pressing a key.

Current observations and environment feedback always override this skill.