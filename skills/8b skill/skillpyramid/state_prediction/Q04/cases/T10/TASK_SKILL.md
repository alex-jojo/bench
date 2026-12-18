# Predict K2 Split Color G Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 with a split case for color G using standardized rearrangement rules.

## Possible Strategies
1. Confirm split case for color G by verifying one card in left half (positions 1-3) and one in right half (positions 4-6).
2. Identify the right card of color G (in right half) and apply the split-case rearrangement rule for K2.
3. Generate the predicted queue state after the press using the defined position transformation.

## Retrieved Lessons
- **move-right-card-to-left-half-in-split-cases**: For K2 (G) in split cases, move the right card to position 3 in the left half.
- **state-prediction-q04-h20**: Confirms K2 split-case behavior moves the right card to left half.
- **state-prediction-q04-h16**: Demonstrates K2 split-case rules with position mapping between source and target halves.

## Execution Checklist
1. **Confirm Split Case**: 
   - Left half (positions 1-3): Check for one G card.
   - Right half (positions 4-6): Check for one G card.
   - Current queue: G50 (position 3) and G85 (position 4) → Valid split case.

2. **Identify Target Positions**: 
   - Right card of G: G85 at position 4.
   - Target position: Position 3 (left half).

3. **Apply Rearrangement**: 
   - Move G85 (position 4) to position 3.
   - Shift existing position 3 (G50) to position 4.
   - Maintain other cards in original positions.

4. **Generate Predicted Queue**: 
   - New queue: [B9, R90, G85, G50, R75, B45].

## Cautions
- Assumes standardized rearrangement rules for K2 split cases.
- Requires verified position mapping between source (right half) and target (left half) halves.
- No evidence for K2 behavior in BOTH_LEFT or BOTH_RIGHT cases; this skill only applies to split cases.