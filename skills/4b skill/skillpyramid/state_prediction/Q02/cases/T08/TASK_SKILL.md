# Key-Color Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/B, K2/G, K3/R) with a specific case (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the inspected color's cards.

## Possible Strategies
1. Identify the color of the pressed key (B, G, or R).
2. Locate the two cards of the inspected color in the queue.
3. Determine their positions to apply the case-specific rearrangement rule.
4. Apply the rule to predict the resulting queue state.

## Retrieved Lessons
- **Key-Color Association**: Each key corresponds to a color (K1: B, K2: G, K3: R). The action affects the two cards of the inspected color.
- **Case-Specific Rules**: 
  - **BOTH_LEFT**: Move the two cards to the left half (positions 1–3).
  - **BOTH_RIGHT**: Move the two cards to the right half (positions 4–6).
  - **SPLIT**: Swap the two cards to balance their positions across the halves.
- **Consistency**: The same key and case always use the same rearrangement rule.

## Execution Checklist
1. **Identify Color**: Confirm the key's assigned color (K2 → G).
2. **Locate Cards**: Find both G cards in the queue. In the initial queue: G13 (pos 2), G59 (pos 3).
3. **Determine Case**: Both cards are in positions 1–3 → **BOTH_LEFT**.
4. **Apply Rule**: Move the two G cards to the left half. Since they are already in the left half, no change is needed.
5. **Predict Queue**: The queue remains unchanged after the press.

## Cautions
- The same key and case always use the same rearrangement rule.
- The queue maintains the same six card IDs, but their positions may change based on the case.
- A press that leaves the queue unchanged still costs one action.
- The final queue must match the goal state to achieve the reward of 1.

Current observations and environment feedback always override this skill.