# Key-Specific Rearrangement for K2 (Red) with Position-Based Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply color-specific rearrangement rules for K2 (Red) based on card positions (BOTH_LEFT/BOTH_RIGHT/SPLIT) to transform the queue state.

## Possible Strategies
1. Identify the positions of both Red cards in the current queue.
2. Confirm the position case (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on the given case.
3. Apply the key-specific transformation rule for K2 (Red) when the case is BOTH_RIGHT.

## Retrieved Lessons
- **card-position-based-rearrangement**: Use position-specific transformations (BOTH_LEFT/BOTH_RIGHT/SPLIT) to rearrange the queue.
- **state-prediction-q08-h01**: For K2 (Red) in BOTH_RIGHT, move the left Red card to position 1 while keeping the right Red card in its original position.
- **state-prediction-q08-h18**: Key-specific rules override shared logic for transformations.

## Execution Checklist
- **Step 1: Identify Red Card Positions**  
  Current queue: [G57, G44, B32, R38, B44, R83]  
  Red cards are at positions 4 (R38) and 6 (R83).  

- **Step 2: Confirm Position Case**  
  Both Red cards are in positions 4-6 → **BOTH_RIGHT**.  

- **Step 3: Apply Transformation for K2 (BOTH_RIGHT)**  
  Move the left Red card (position 4) to position 1.  
  The right Red card (position 6) remains unchanged.  

- **Resulting Queue**:  
  [R38, G57, G44, B32, B44, R83]

## Cautions
- Assumes the transformation rule for K2 in BOTH_RIGHT is consistent with the provided examples.
- Requires exactly two Red cards in the queue.
- Does not modify non-Red cards unless specified by higher-level rules.