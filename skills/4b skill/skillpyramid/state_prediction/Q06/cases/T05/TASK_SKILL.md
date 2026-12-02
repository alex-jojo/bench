# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and case BOTH_LEFT, following color-specific positional rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.  
2. Check their positions: if both are in the left half (positions 1–3), swap them according to the BOTH_LEFT rule.  
3. Maintain other cards in their original order.  

## Retrieved Lessons
- **key-color-position-rearrangement**: Rearrange cards based on color and positional state (BOTH_LEFT/BOTH_RIGHT/SPLIT).  
- **state-prediction-q06-h07**: K1 (G) swaps G cards when they are in the left half.  
- **state-prediction-q06-h03**: BOTH_LEFT case requires swapping cards in the left half.  

## Execution Checklist
1. **Identify G cards**: Locate the two G cards in the current queue.  
   - Current queue: B75 (pos1), G33 (pos2), G19 (pos3), R54 (pos4), B14 (pos5), R23 (pos6).  
   - G cards are at positions 2 and 3 (both in left half).  

2. **Apply BOTH_LEFT rule**: Swap the two G cards.  
   - Swap G33 (pos2) and G19 (pos3).  

3. **Maintain other cards**: Leave R54, B14, R23 in their original positions.  

4. **Verify result**: Confirm the queue reflects the swapped G cards and unaltered other cards.  

## Cautions
- Ensure the color matches K1's inspection color (G).  
- Verify the case applies to left half positions (1–3).  
- Do not move other cards unless explicitly required by the rule.  
- Current observations and environment feedback always override this skill.