# Queue Transition Prediction by Key and Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next front-to-back order of six distinct cards without spending an action to test the prediction.

## Possible Strategies
Classify the selected key from the queue before the transition, then use evidence from the same instance, key, and case to identify the rearrangement. These are separate checks: knowing the case does not by itself determine the result. If credible rules predict different orders for the current layout, identify the uncertainty rather than presenting one as confirmed.

## Retrieved Lessons
The Q01 records support the following rule for K1/SPLIT: move the red card from the right half to the front, preserving the relative order of the other five cards. The right-half red moved from slot 4 in H03, H04, and H07, from slot 5 in H11, and from slot 6 in H06, H08, and H12. The source slot varies with the red card’s location, so a fixed queue rotation does not fit the evidence. Neither swapping the two reds nor moving both reds to the front fits the records.

## Execution Checklist
1. Read the instance, selected key, and current queue. Confirm the key’s inspected color from the instance map; in Q01, K1 inspects red. Use color to locate the two cards, but keep their full IDs for the prediction.
2. Number the current slots 1–6 from front to back. Classify the inspected pair as BOTH_LEFT if both slots are 1–3, BOTH_RIGHT if both are 4–6, or SPLIT if one is in each half.
3. For Q01 K1/SPLIT, take the red card in slots 4–6 out of the sequence and place it first. Keep the other five cards in their original order. For any other key, case, or instance, require matching evidence instead of transferring this rule.
4. Verify that the prediction contains all six original IDs exactly once and that the five cards not moved retain their relative order. Output the exact next queue from front to back.
5. As a check on T05, R87 and R33 occupy slots 1 and 6, so the case is SPLIT and R33 moves to the front. The predicted queue is **R33 R87 G59 B80 B85 G1**.

## Cautions
Do not substitute a color pattern for an exact ID order or assume the queue stays unchanged when evidence is missing. Reclassify from the new queue before predicting any subsequent transition. T05 allows one submission and provides no executable action space, so verify the prediction before using that submission rather than relying on a trial press.

Current observations and environment feedback always override this skill.