# Predict Queue After K3 Split G

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a key press for K3 (G) with SPLIT position case to rearrange the two G cards based on color-specific rules.

## Possible Strategies
Identify the two G cards, determine their positions, apply the SPLIT case rule for K3, and compute the new queue order.

## Retrieved Lessons
- **key-press-color-position-adjustment**: Rearrange two cards of the inspected color based on their initial positions and color-specific rules.
- **state-prediction-q07-h15**: Apply color-specific rearrangement logic for key presses.

## Execution Checklist
1. **Locate both G cards**: Current queue is [G23, R93, B30, R67, G10, B82]. The G cards are at positions 1 (G23) and 5 (G10).
2. **Determine position case**: One G card in first half (position 1), one in second half (position 5) → SPLIT.
3. **Apply K3 (G) SPLIT rule**: Swap the two G cards to positions 1 and 3.
   - G10 (position 5) moves to position 1.
   - G23 (position 1) moves to position 3.
4. **Generate predicted queue**: 
   - New positions: [G10, R93, G23, R67, B30, B82].

## Cautions
- Ensure the position case (SPLIT) is correctly identified.
- Color-specific rules (K3 G SPLIT) must be applied consistently.
- Current observations and environment feedback always override this skill.