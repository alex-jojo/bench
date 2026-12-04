# Key-Press Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue transformations after key presses in a deterministic rearrangement system with color-based rules.

## Possible Strategies
1. Identify the inspected color via key mapping (K1→R, K2→G, K3→B)
2. Locate both cards of the inspected color in the queue
3. Classify their positions as BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (one in each half)
4. Apply key-specific rearrangement rules for the identified configuration
5. Compute the new queue configuration after the press

## Retrieved Lessons
- **key-color-positional-rearrangement-schema**: Provides high-level framework for key-activated color-based rearrangement
- **state-prediction-q04-h05**: Confirms that for K1/R/SPLIT, the right red card is moved toward the left half
- **state-prediction-q04-h04**: Shows consistent pattern of moving the right card of the inspected color toward the left half when split
- **state-prediction-q04-h16**: Demonstrates specific positional swaps for K1 in BOTH_LEFT configuration

## Execution Checklist
1. **Identify inspected color**: For K1, the inspected color is R (red)
2. **Locate red cards**: In current queue [G77, G73, R25, R10, B75, B38], red cards are at positions 3 (R25) and 4 (R10)
3. **Classify position case**: One red in positions 1-3 (position 3), one in positions 4-6 (position 4) → SPLIT
4. **Apply K1/SPLIT rule**: Based on state-prediction-q04-h04, move the right red card (position 4) to the left half (position 3)
5. **Compute new queue**:
   - Original: [G77, G73, R25, R10, B75, B38]
   - After moving R10 from position 4 to 3: [G77, G73, R10, R25, B75, B38]

## Cautions
- No confirmed rules for K1 when red cards are in BOTH_LEFT or BOTH_RIGHT configurations
- Position classification must strictly follow 1-3 vs 4-6 boundary
- Rearrangement rules may vary between keys and instances
- The observed rule for SPLIT cases may not apply universally without further testing

Current observations and environment feedback always override this skill.