# Color-Position Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) based on the inspection color and position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key's associated color (K1→G, K2→R, K3→B)
2. Classify the position case based on the two cards of the target color
3. Apply the conditional rearrangement rule for the specific key-color-case combination
4. Generate the next_state by reordering the queue according to the rule

## Retrieved Lessons
- **K1 (G) BOTH_RIGHT**: Swap the two G cards in positions 4-6 with the first two cards of the left half (positions 1-2)
- **General Rule**: For BOTH_RIGHT cases, the target color cards in the right half swap with the left half's first two cards
- **Verification**: Confirm the position case classification matches the observed card positions before applying rules

## Execution Checklist
- **Identify Key**: K1 corresponds to color G
- **Classify Case**: Both G cards (positions 4 and 5) are in the right half → BOTH_RIGHT
- **Apply Rule**: Swap G cards (positions 4 and 5) with left half's first two cards (positions 1 and 2)
- **Generate Next State**:
  - New positions: [G12, G93, R59, R28, B26, B47]
  - Verification: Confirm G cards moved to positions 1-2 and original left half cards moved to positions 4-5

## Cautions
- Assumes consistent rule application across states
- Requires accurate initial position detection
- Unobserved cases (e.g., K3 BOTH_LEFT) require fallback to lower-level skill implementations
- Preserves the distinct behavioral patterns from source skills

Current observations and environment feedback always override this skill.