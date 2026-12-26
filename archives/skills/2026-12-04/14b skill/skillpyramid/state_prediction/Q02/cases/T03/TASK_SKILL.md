# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement-prediction for queue states after key presses (K1/B, K2/G, K3/R) based on color distribution and position cases (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the key's inspection color (K2→G).
2. Locate both cards of that color in the queue.
3. Determine their spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT).
4. Apply the key-specific rearrangement rule for that configuration.
5. Infer the new queue state based on observed patterns.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Provides foundational schema for conditional swaps based on color and position.
- **conditional-color-based-card-rearrangement-strategy**: Guides selection of lower-level rules based on color and configuration.
- **state-prediction-q02-h04**: Confirms that when K2 (G) is pressed and green cards are in **BOTH_RIGHT** (positions 4-6), the **second green card (position 5)** moves to the **front (position 1)** and the **first green card (position 4)** moves to **position 5**.

## Execution Checklist
1. **Identify inspection color**: K2 → G.
2. **Locate green cards**: G8 (position 4), G96 (position 5).
3. **Verify position case**: BOTH_RIGHT (positions 4-6).
4. **Apply rule from state-prediction-q02-h04**:
   - Move G96 (position 5) to position 1.
   - Move G8 (position 4) to position 5.
5. **Predict new queue**: [G96, R49, B49, R68, G8, B84].

## Cautions
- Assumes deterministic environment behavior as observed in trajectory H04.
- Rules for untested configurations (e.g., K2 with SPLIT green cards) are unknown.
- If the environment's rules deviate from observed patterns, this prediction may fail.

Current observations and environment feedback always override this skill.