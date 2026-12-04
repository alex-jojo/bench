# Color-Key Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the inspection color mapping and the spatial distribution of the target color cards (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
Apply key-specific color distribution rules to rearrange cards based on position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) and inspection color mapping. Use observed patterns from state-prediction-q06-h15 for K2 (Blue) in the BOTH_RIGHT case.

## Retrieved Lessons
- **color-distribution-based-rearrangement**: Establishes foundation for color-specific transformation rules
- **hierarchical-card-rearrangement-framework**: Provides structure for applying key-specific modular rules
- **state-prediction-q06-h15**: Confirms that pressing K2 with both blue cards in the right half swaps position 2 with the rightmost blue card (position 6)

## Execution Checklist
1. **Identify target color**: From inspection_colors map, K2 inspects color B (blue)
2. **Locate target color cards**: In current queue [R71, G58, G46, B93, R40, B70], blue cards are at positions 4 (B93) and 6 (B70)
3. **Determine position case**: Both blue cards are in positions 4-6 → BOTH_RIGHT
4. **Apply key-specific rule**: For K2 in BOTH_RIGHT case, swap position 2 with the rightmost blue card (position 6)
5. **Predict resulting queue**:
   - Original: [R71, G58, G46, B93, R40, B70]
   - After swap: [R71, B70, G46, B93, R40, G58]

## Cautions
- Assumes the rule from state-prediction-q06-h15 applies universally for K2 in BOTH_RIGHT cases
- Does not account for untested scenarios (e.g., K2 in SPLIT case)
- Requires explicit knowledge of key-case-specific rules not provided in context

Current observations and environment feedback always override this skill.