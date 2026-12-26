# Predict K3 Rearrangement with Color B and BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) when both B cards are in the left half (positions 1–3).

## Possible Strategies
1. Confirm K3 inspects color B (as per inspection_colors).
2. Verify the position case is BOTH_LEFT for B cards.
3. Apply the color-position-swap rule for BOTH_LEFT: move both B cards to the right half (positions 4–6) while maintaining their original order.
4. Predict the new queue configuration after rearrangement.

## Retrieved Lessons
- **color-position-swap**: Move both B cards to the right half (positions 4–6) while maintaining their original order.
- **state-prediction-q11-h16**: K3 (B) in BOTH_LEFT case triggers movement to right half.
- **state-prediction-q11-h06**: Delegate to color-position-swap for consistent rearrangement rules.

## Execution Checklist
1. **Confirm Color and Case**:  
   - K3 inspects color B.  
   - B cards are in positions 1 (B21) and 3 (B71) → BOTH_LEFT.  

2. **Apply Rearrangement Rule**:  
   - Move B21 (position 1) to position 4.  
   - Move B71 (position 3) to position 5.  
   - Maintain original order of B cards.  

3. **Predict New Queue**:  
   - Left half (positions 1–3): R55 (original position 2), G74 (original position 4), G94 (original position 5).  
   - Right half (positions 4–6): B21 (original position 1), B71 (original position 3), R82 (original position 6).  

## Cautions
- Assumes consistent rearrangement rules for K3/B in BOTH_LEFT case.  
- Requires valid action space for execution (e.g., pressing K3).  
- No overlapping moves or simultaneous key presses.  
- The queue must maintain six distinct cards throughout the process.  

Current observations and environment feedback always override this skill.