# Color Queue Rearrangement Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) based on the color configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the inspected color cards.

## Possible Strategies
1. Identify target color cards for the pressed key
2. Classify their position case (BOTH_LEFT/BOTH_RIGHT/SPLIT)
3. Apply configuration-specific rule for the key-color pair
4. Compute resulting queue state based on observed patterns

## Retrieved Lessons
- **color-configuration-based-queue-rearrangement-framework**: Provides schema for color-specific queue manipulation
- **conditional-rearrangement-strategy**: Defines configuration-based action patterns
- **state-prediction-q12-h19**: Observes that K2 (G) with BOTH_LEFT rotates the left half right once
- **state-prediction-q12-h01**: Confirms K2 (G) with BOTH_LEFT moves G cards within left half

## Execution Checklist
1. **Identify Target Cards**: For K2 (G), locate both G cards in the queue
   - Current queue: [R77, G91, G68, B76, B31, R51]
   - G cards at positions 2 (G91) and 3 (G68)

2. **Determine Position Case**: Both G cards are in positions 1-3 → BOTH_LEFT

3. **Apply Configuration-Specific Rule**: 
   - From **state-prediction-q12-h19**: When K2 (G) is pressed with BOTH_LEFT, rotate the left half (positions 1-3) right once
   - Original left half: [R77, G91, G68] → Rotated right once becomes [G68, R77, G91]

4. **Compute Resulting Queue**:
   - New left half: [G68, R77, G91]
   - Right half remains unchanged: [B76, B31, R51]
   - Final queue: [G68, R77, G91, B76, B31, R51]

## Cautions
- Rearrangement rules may vary between instances; position case determination must be precise
- Avoid assumptions about untested configurations (e.g., K2 with G cards in BOTH_RIGHT)
- Dependent on unobserved environment-specific rules for edge cases

Current observations and environment feedback always override this skill.