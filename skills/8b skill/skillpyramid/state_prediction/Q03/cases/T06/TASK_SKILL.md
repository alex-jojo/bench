# Predict K3 Press on Split B Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the color B is inspected and the position case is SPLIT.

## Possible Strategies
1. Verify B card positions confirm SPLIT case (one in left half, one in right half)
2. Apply K3's split case transformation rule for color B
3. Predict resulting queue configuration based on rearrangement rules

## Retrieved Lessons
- **K3 Split Case Rule (state-prediction-q03-h19):** When B cards are split, pressing K3 moves the left card one position left and the right card one position right. 
- **Color-Driven Logic (color-driven-positional-rearrangement):** Split cases require moving the left card further left while preserving the right card's position.
- **Consistent Rules (state-prediction-q03-h04):** The same key/color pair uses identical rearrangement rules across all instances.

## Execution Checklist
1. **Verify SPLIT Case:** Confirm B cards are at positions 2 (left half) and 6 (right half) in the current queue.
2. **Apply Transformation:** 
   - Move left B card (position 2) to position 1.
   - Move right B card (position 6) to position 5.
3. **Predict Result:** 
   - New queue: [B63, R90, G42, R75, B60, G83]

## Cautions
- Assumes consistent rearrangement rules for K3/B split cases.
- Requires explicit definition of split case transformation (left card moves left, right card moves right).
- No evidence for alternative behaviors in untested configurations.

Current observations and environment feedback always override this skill.