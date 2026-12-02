# Key-Color Queue Prediction Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1/K2/K3) with specified color and case (BOTH_LEFT/BOTH_RIGHT/SPLIT).

## Possible Strategies
1. Identify the key's color (R/G/B) from the inspection_colors map.
2. Locate both cards of the key's color in the current queue.
3. Determine the case (BOTH_LEFT/BOTH_RIGHT/SPLIT) based on their positions.
4. Apply the rearrangement rule for the given case.
5. Simulate the key press effect on the queue.

## Retrieved Lessons
- **K2 (G) split**: Move the right G card to the front and the left G card to the position after the front (state-prediction-q04-h02).
- **SPLIT case**: Swap the two cards directly (state-prediction-q04-h07).

## Execution Checklist
1. **Identify Key Color**: K2 → G.
2. **Locate Cards**: G50 (position 3), G85 (position 4).
3. **Determine Case**: SPLIT (one in each half).
4. **Apply Rule**: 
   - Move G85 (right G) to front (position 1).
   - Move G50 (left G) to position after front (position 2).
5. **Simulate Press**: 
   - New queue: [G85, G50, B9, R90, R75, B45].

## Cautions
- Rearrangement rules depend on the current state and case; assume fixed rules for the same key and case combination.
- A press that leaves the queue unchanged still costs one action.
- The target state must be reachable within the budget.

Current observations and environment feedback always override this skill.