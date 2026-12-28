# Color-Based Key-Driven Card Rearrangement Merged

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with BOTH_LEFT case, applying color-position-driven rearrangement rules.

## Possible Strategies
1. Identify the target color (Green) for K2.  
2. Locate both Green cards in the queue.  
3. Confirm they are in positions 1-3 (BOTH_LEFT case).  
4. Apply the rearrangement rule: swap front Green card with position 2, back Green card with position 6.  
5. Generate the resulting queue state.

## Retrieved Lessons
- **K2 (Green) with BOTH_LEFT**: Swap front Green card with position 2, back Green card with position 6 (state-prediction-q12-h17).  
- **Position-based rules**: Rearrangement depends on initial card positions (state-prediction-q12-h20).  
- **Consistency assumption**: Same key and case use consistent rules (color-based-key-driven-card-rearrangement-merged).

## Execution Checklist
- **Current Queue**: G63 R15 G37 B38 B64 R55  
- **Target Color**: Green (K2)  
- **Case**: BOTH_LEFT (both Green cards in positions 1-3)  
- **Action**: Swap front Green (position 1) with position 2, back Green (position 3) with position 6.  

## Cautions
- Rules apply only when the target color has exactly two instances.  
- The same key and case always use consistent rearrangement rules.  
- Environment feedback may override predicted outcomes.  

Current observations and environment feedback always override this skill.