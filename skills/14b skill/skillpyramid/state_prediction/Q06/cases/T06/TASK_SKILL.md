# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for queue rearrangement after pressing a key (K1, K2, K3) in instance Q06, based on the inspected color's position case (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the key's inspected color (K1: G, K2: B, K3: R)
2. Locate both cards of that color in the current queue
3. Determine position case (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply key-specific rearrangement rule for the identified case

## Retrieved Lessons
- From `state-prediction-q06-h10`: When K3 (R) is pressed with a SPLIT case (one R in positions 1–3, one in 4–6), the queue rearranges as [6, 1, 2, 3, 4, 5] (move position 6 to front, others shift right)
- From `state-prediction-q06-h13`: K3 (R) has limited observed rules, with only one confirmed case for SPLIT

## Execution Checklist
1. **Identify inspected color**: For K3, the inspected color is R
2. **Locate R cards**: In current queue `[G97, R73, G27, B92, R93, B58]`, R cards are at positions 2 and 5
3. **Determine position case**: One R in positions 1–3 (position 2), one in 4–6 (position 5) → SPLIT
4. **Apply rule**: For K3 (R) SPLIT, move position 6 to front and shift others right
   - New queue: `[B58, G97, R73, G27, B92, R93]`

## Cautions
- Rule for K3 (R) SPLIT is based on one observed case in H10; limited validation
- Avoid assumptions for untested branches (e.g., K3 with BOTH_LEFT or BOTH_RIGHT)
- Always verify against current observation and environment feedback

Current observations and environment feedback always override this skill.