# Color-Driven Card Rearrangement Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To predict the queue state after pressing K3 (color B) with case BOTH_LEFT, applying color-specific positional rules to rearrange the cards.

## Possible Strategies
1. Identify the two B cards in the current queue.  
2. Determine the positional case (BOTH_LEFT/RIGHT/SPLIT).  
3. Apply the rearrangement rule for K3 and the identified case.  
4. Generate the resulting queue after the press.

## Retrieved Lessons
- **Color-specific rules**: K3 (B) swaps B cards based on their positions.  
- **BOTH_LEFT rule**: When both B cards are in the left half (positions 1–3), they are swapped to the right half, reversing their order.  
- **Example from state-prediction-q11-h01**: B cards in positions 1–3 are moved to the right half, reversed.  

## Execution Checklist
1. **Locate B cards**: Current queue is [B21, R55, B71, G74, G94, R82]. B cards are at positions 1 and 3 (BOTH_LEFT).  
2. **Apply rule**: Swap B cards to the right half, reversing their order.  
   - Original B cards: B21 (1), B71 (3).  
   - After swap: B71 (4), B21 (5).  
3. **Update queue**:  
   - Right half (positions 4–6) becomes [B71, B21, R82].  
   - Left half (positions 1–3) becomes [G74, R55, G94].  
   - Final queue: [G74, R55, G94, B71, B21, R82].  

## Cautions
- Assumes consistent key-case-rearrangement mapping.  
- If the queue state changes unexpectedly between presses, the skill may fail.  
- The rule for BOTH_LEFT assumes the B cards are moved to the right half, reversing their order.  

Current observations and environment feedback always override this skill.