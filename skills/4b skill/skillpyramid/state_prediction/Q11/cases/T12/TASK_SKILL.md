# Key-Driven Queue Rearrangement for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a case of BOTH_LEFT, applying color-specific rearrangement rules based on card positions.

## Possible Strategies
1. Identify Green cards in the current queue.  
2. Check if both are in the left half (positions 1-3).  
3. Apply the BOTH_LEFT rule: move Green cards to the right half (positions 4-6), swapping with the first two cards in the right half.  
4. Generate the resulting queue state.  

## Retrieved Lessons
- **key-driven-queue-rearrangement-framework**: Position-based case logic for rearrangement.  
- **state-prediction-q11-h06**: K2 (Green) moves cards to the right half when in BOTH_LEFT.  
- **state-prediction-q11-h05**: Consistent swapping of Green cards regardless of initial positions.  

## Execution Checklist
1. **Identify Green cards**: Locate both Green cards in the current queue.  
   - Current queue: R59 (1), G45 (2), G92 (3), B94 (4), R30 (5), B36 (6).  
   - Green cards are at positions 2 and 3 (BOTH_LEFT case).  

2. **Apply BOTH_LEFT rule**: Move Green cards to the right half (positions 4-6).  
   - Swap Green cards (positions 2 and 3) with the first two cards in the right half (positions 4 and 5).  
   - New positions:  
     - Position 2: B94 (from 4)  
     - Position 3: R30 (from 5)  
     - Position 4: G45 (from 2)  
     - Position 5: G92 (from 3)  

3. **Generate new queue**:  
   - Resulting queue: R59, B94, R30, G45, G92, B36.  

## Cautions
- Assumes the same rearrangement rule applies for the same key and case.  
- Does not account for dynamic changes in card positions beyond initial observation.  
- Verify that the rule applies consistently in untested cases.  

Current observations and environment feedback always override this skill.