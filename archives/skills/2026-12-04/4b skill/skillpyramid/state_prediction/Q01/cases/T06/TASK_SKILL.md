# Color-Specific Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) by rearranging color pairs based on their initial positions and the specified case (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Possible Strategies
1. Identify the two cards of the color assigned to the pressed key (R, B, or G).  
2. Determine their positions relative to the case:  
   - **BOTH_LEFT**: Both cards are in positions 1–3.  
   - **BOTH_RIGHT**: Both cards are in positions 4–6.  
   - **SPLIT**: One card is in each half.  
3. Apply the corresponding rearrangement rule:  
   - **BOTH_LEFT**: Leave the cards unchanged.  
   - **BOTH_RIGHT**: Leave the cards unchanged.  
   - **SPLIT**: Swap the cards between halves.  

## Retrieved Lessons
- **Color-Specific Position-Based Rearrangement Framework**: Ensures consistency in applying case-specific rules for color pairs.  
- **State-Prediction-Q01-H08**: Confirms that **BOTH_LEFT** cases leave cards in their original positions.  
- **State-Prediction-Q01-H12**: Highlights that key presses universally swap color pairs, but this is overridden by case-specific rules (e.g., **BOTH_LEFT** leaves cards unchanged).  

## Execution Checklist
- **Identify color cards**: Locate both instances of the target color (R, B, or G) in the queue.  
- **Determine case**: Check if the cards are in **BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT**.  
- **Apply rule**:  
   - For **BOTH_LEFT** or **BOTH_RIGHT**: Leave the cards in their current positions.  
   - For **SPLIT**: Swap the cards between the halves.  
- **Verify**: Confirm the queue reflects the rearrangement rule applied.  

## Cautions
- **Case specificity**: Always prioritize the case (BOTH_LEFT/BOTH_RIGHT/SPLIT) over general swap rules.  
- **Color identification**: Ensure both cards of the assigned color are correctly identified before applying rules.  
- **Budget constraints**: A press that leaves the queue unchanged still costs one action.  

Current observations and environment feedback always override this skill.