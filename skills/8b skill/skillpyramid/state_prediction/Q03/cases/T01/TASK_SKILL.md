# Color-Position Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) based on its associated color and position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key (K1, K2, K3) and its associated color (G, R, B)
2. Classify the position case based on the two cards of the color
3. Apply the specific rearrangement rule for the key-color-position combination
4. Generate the new queue order while preserving card IDs

## Retrieved Lessons
- **K1 (G) BOTH_LEFT**: Swap G cards (positions 1-3) with first two cards of right half (positions 4-6)
- **K2 (R) BOTH_LEFT**: Swap R cards with first two cards of right half
- **K3 (B) BOTH_LEFT**: Swap B cards with last two cards of right half
- **K1 (G) SPLIT**: Move left G card to position 1
- **K2 (R) SPLIT**: Move left R card to next position in left half
- **K3 (B) SPLIT**: Move left B card to position 5

## Execution Checklist
1. **Verify Position Case**: Confirm both G cards are in positions 1-3 (BOTH_LEFT)
2. **Apply Rule**: Swap G cards (positions 2 and 3) with first two cards of right half (positions 4 and 5)
3. **Generate New Queue**:
   - Position 1: B13 (unchanged)
   - Position 2: R22 (from position 4)
   - Position 3: R23 (from position 5)
   - Position 4: G88 (from position 2)
   - Position 5: G35 (from position 3)
   - Position 6: B93 (unchanged)
4. **Validate**: Confirm new queue matches expected pattern

## Cautions
- Ensure rules don't inadvertently change queue when cards are already in target positions
- Verify position case classification matches observed card positions
- Handle unobserved cases (e.g., K3 BOTH_LEFT) with fallback strategies

Current observations and environment feedback always override this skill.