# Color-Driven Rearrangement Based on Key and Card Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color R) with a split case, applying color-position-based rearrangement rules.

## Possible Strategies
1. Identify both R cards in the current queue.  
2. Determine their positions (split: one in first half, one in second half).  
3. Apply the split case rule for K2 (R): swap cards to adjacent positions in the first half.  
4. Generate the predicted queue state after rearrangement.

## Retrieved Lessons
- **K2 (R) - SPLIT**: Cards are swapped to adjacent positions in the first half (e.g., R cards in positions 3→2 and 4→3).  
- **Color-Position Mapping**: Rearrangement depends on the key's color and the cards' initial positions.  
- **Consistency Across Key Cases**: Same key and case use the same rule (e.g., split case for K2 always swaps to first half).  

## Execution Checklist
1. **Identify R cards**: Locate both R cards in the current queue.  
   - Current queue: R62 (pos 2), R65 (pos 4) → split case.  
2. **Determine position case**: Confirm one card in first half (pos 1–3), one in second half (pos 4–6).  
3. **Apply split rule for K2 (R)**:  
   - Swap R65 (pos 4) to position 3, R62 (pos 2) to position 2 (adjacent in first half).  
4. **Generate predicted queue**:  
   - New queue: [G5, R65, R62, G85, B31, B93].  

## Cautions
- Rules are based on observed examples (e.g., H10, H17) and may vary in untested scenarios.  
- Pressing K2 with split case always costs one action, even if the queue remains unchanged.  
- The split rule for K2 assumes cards are swapped to adjacent positions in the first half; exceptions may exist.  
- Current observations and environment feedback always override this skill.