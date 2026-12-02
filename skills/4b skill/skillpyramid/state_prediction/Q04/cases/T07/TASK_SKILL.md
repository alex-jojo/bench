# Key-Color Queue Rearrangement Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/K2/K3) based on the inspection color and case (BOTH_LEFT/BOTH_RIGHT/SPLIT). The goal is to determine how the queue transforms after the key press.

## Possible Strategies
1. Identify the inspection color (R/G/B) for the key (K1=R, K2=G, K3=B)
2. Locate the two cards of the inspection color in the current queue
3. Determine their positions relative to the case boundary (BOTH_LEFT: positions 1–3, BOTH_RIGHT: 4–6, SPLIT: one in each half)
4. Apply the corresponding rearrangement rule based on the case
5. Predict the resulting queue state after the key press

## Retrieved Lessons
- **BOTH_LEFT Rule (K1=R):** Swap the two R cards with the first and third positions in the queue. If they are already in these positions, the queue remains unchanged.
- **BOTH_RIGHT Rule (K3=B):** Swap the two B cards with the fourth and sixth positions in the queue.
- **SPLIT Rule:** Swap the two cards directly between the halves.

## Execution Checklist
1. **Identify Inspection Color:** Confirm K1=R, K2=G, K3=B.
2. **Locate Cards:** Find the two cards of the inspection color (R in this case).
3. **Check Positions:** 
   - R38 (position 1) and R36 (position 3) are both in the first half → apply BOTH_LEFT rule.
4. **Apply Rule:** 
   - Swap R38 and R36 (already in first and third positions). The queue remains unchanged.
5. **Predict Result:** The queue after pressing K1 remains [R38, G57, R36, B25, G86, B17].

## Cautions
- The same key and case combination always uses the same rearrangement rule.
- A press that leaves the queue unchanged still costs one action.
- The target state must be reachable within the budget.
- If the queue remains unchanged, the action is counted but does not contribute to the reward.

Current observations and environment feedback always override this skill.