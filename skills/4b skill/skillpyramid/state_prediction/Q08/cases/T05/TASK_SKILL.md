# Predict Queue After K2 Press with BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (inspect color R) with BOTH_RIGHT case, following color-driven rearrangement rules based on card positions.

## Possible Strategies
1. Identify the two R cards in the current queue.  
2. Verify their positions match BOTH_RIGHT criteria (positions 4–6).  
3. Apply K2's color-specific rearrangement rule for BOTH_RIGHT: swap the second R card (higher position) with position 3.  
4. Generate the predicted queue state after the rearrangement.

## Retrieved Lessons
- **color-driven-rearrangement-based-on-key-and-card-positions**: Rules for color-based rearrangements depend on the key and card positions.  
- **state-prediction-q08-h15**: For K2 (R) in BOTH_RIGHT, the second R card swaps with position 3.  
- **state-prediction-q08-h17**: For K2 (R) in BOTH_RIGHT, the queue may remain unchanged if no explicit swap is required.  

## Execution Checklist
1. **Identify R cards**: Locate both R cards in the current queue.  
   - Current queue: R38 (position 4), R83 (position 6).  
2. **Verify case**: Confirm both R cards are in positions 4–6 (BOTH_RIGHT).  
3. **Apply rule**: Swap the second R card (position 6) with position 3.  
   - Position 3: B32 → R83  
   - Position 6: B32 → B32 (no change if rule is overridden).  
4. **Generate prediction**: New queue: [G57, G44, R83, R38, B44, B32].  

## Cautions
- Rules may vary based on trajectory-specific conditions.  
- Environment feedback may override predicted outcomes.  
- If no change occurs, the queue remains unchanged (costs one action).  
- Ensure the same key and case use consistent rearrangement rules.  

Current observations and environment feedback always override this skill.