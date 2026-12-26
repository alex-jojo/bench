# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (Green) with a SPLIT color-position case, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify the positions of both Green cards in the current queue.
2. Confirm the SPLIT case (one card in the left half, one in the right half).
3. Apply the color-specific rule for K2 (Green) in SPLIT cases: move the right Green card to the left half, swapping it with the card currently in the left half's position.
4. Compute the new queue configuration after rearrangement.

## Retrieved Lessons
- **K2 (Green) - SPLIT Case:** Move the right Green card to the left half, swapping it with the card in the left half's position (e.g., position 3). This is consistent with observed examples in state-prediction-q12-h03 and state-prediction-q12-h07.

## Execution Checklist
- **Step 1:** Identify Green card positions in the current queue.  
  - Current queue: B48 (1), G49 (2), B58 (3), R10 (4), G97 (5), R30 (6).  
  - Green cards at positions 2 (left) and 5 (right) → SPLIT case.  

- **Step 2:** Apply K2 (Green) SPLIT rule.  
  - Move the right Green card (G97 at position 5) to the left half.  
  - Swap G97 with the card at position 3 (B58).  

- **Step 3:** Compute new queue.  
  - Resulting queue: B48 (1), G49 (2), G97 (3), R10 (4), B58 (5), R30 (6).  

## Cautions
- Assumes consistent swapping behavior for K2 in SPLIT cases.  
- Requires accurate initial position detection.  
- No evidence for edge cases (e.g., K2 in BOTH_LEFT or BOTH_RIGHT).  
Current observations and environment feedback always override this skill.