# Color-Based Key-Driven Card Rearrangement Merged

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with BOTH_LEFT case, based on color-specific rules and position-based rearrangement logic.

## Possible Strategies
1. Identify the target color (Green) for K2.  
2. Locate both Green cards in the current queue (positions 2 and 3).  
3. Apply the rearrangement rule for BOTH_LEFT: swap the front Green card (position 2) with position 2 (no change) and the back Green card (position 3) with position 6.  
4. Generate the next_state by reordering the cards according to the rule.

## Retrieved Lessons
- **color-based-key-driven-card-rearrangement-merged**: Maps key colors (K2: Green) and applies position-based rules (BOTH_LEFT).  
- **state-prediction-q12-h17**: Defines K2 (G) with BOTH_LEFT as swapping front G (position 1) with 2 and back G (position 3) with 6.  
- **state-prediction-q12-h20**: Confirms that for K2 (G) in BOTH_LEFT, Green cards are moved to the front when in the left half.

## Execution Checklist
1. **Identify Target Color**: K2 corresponds to Green.  
2. **Locate Green Cards**: Positions 2 (G91) and 3 (G68).  
3. **Apply Rule for BOTH_LEFT**:  
   - Front Green (position 2) remains unchanged.  
   - Back Green (position 3) moves to position 6.  
4. **Generate Next State**:  
   - New queue: [R77, G91, B76, B31, R51, G68].  

## Cautions
- Assumes consistency in rule application for same key/case combinations.  
- Environment feedback may override predicted outcomes.  
- Conflicting rules between retrieved skills may require further validation.  

Current observations and environment feedback always override this skill.