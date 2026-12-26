# Predict Color-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) with a specified case (BOTH_LEFT, BOTH_RIGHT, or SPLIT), based on the color assigned to the key and the positional relationship of the two cards of that color.

## Possible Strategies
1. Identify the two cards of the target color (assigned to the pressed key).  
2. Determine their positional relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on the case.  
3. Apply the rearrangement rule:  
   - **SPLIT**: Swap the two cards between the halves (left and right).  
   - **BOTH_LEFT**: Leave the cards unchanged (they are both in positions 1–3).  
   - **BOTH_RIGHT**: Leave the cards unchanged (they are both in positions 4–6).  
4. Execute the rearrangement, ensuring the same rule applies consistently for the same key and case.

## Retrieved Lessons
- **state-prediction-q01-h12**: Pressing a key swaps the two cards of the assigned color regardless of their positions.  
- **color-specific-position-based-rearrangement-framework**: The case (BOTH_LEFT/BOTH_RIGHT/SPLIT) determines the rearrangement method.  
- **state-prediction-q01-h08**: For SPLIT, swap the two cards between the halves.  

## Execution Checklist
1. **Identify target color**: K2 is assigned to blue (B). Locate both blue cards in the queue.  
   - Current queue: `G91 B83 G77 R73 B5 R58` → Blue cards are at positions 2 (B83) and 5 (B5).  
2. **Determine case**: One blue card is in the first half (position 2), the other in the second half (position 5) → **SPLIT**.  
3. **Apply SPLIT rule**: Swap the two blue cards between the halves.  
   - B83 (position 2) ↔ B5 (position 5).  
4. **Predict new queue**:  
   - After swapping: `G91 B5 G77 R73 B83 R58`.  

## Cautions
- The case (SPLIT, BOTH_LEFT, or BOTH_RIGHT) dictates the rearrangement method.  
- Ensure the target color has exactly two instances in the queue.  
- If the case is SPLIT, the two cards are swapped regardless of their initial positions.  
- The same key and case always use the same rearrangement rule.  

Current observations and environment feedback always override this skill.