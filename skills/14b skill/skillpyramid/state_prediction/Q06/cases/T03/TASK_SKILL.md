# Color-Key-Position Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue state after pressing a key (K1, K2, K3) based on the inspected color's position case (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
Use color distribution patterns and key-specific transformation rules to determine card positions after pressing a key. For K2 (Blue) in the SPLIT case, apply the observed rule from state-prediction-q06-h15 where blue cards are moved to positions 3 and 5.

## Retrieved Lessons
- **color-distribution-based-rearrangement**: Provides foundation for color-based transformation logic.
- **hierarchical-card-rearrangement-framework**: Offers structure for applying key-specific rules.
- **state-prediction-q06-h15**: Observes that K2 swaps blue cards in SPLIT case to positions 3 and 5 (e.g., B1 from position 2 to 3, B63 from position 4 to 5).

## Execution Checklist
1. Identify the inspected color (B for K2).
2. Locate the two blue cards in the queue: B1 (position 2) and B63 (position 4).
3. Confirm the SPLIT case (one card in left half, one in right half).
4. Apply the K2-specific SPLIT rule: move left blue card to position 3 and right blue card to position 5.
5. Update the queue accordingly: [G92, G76, B1, R89, B63, R45].

## Cautions
- Specific transformation rules may vary between instances.
- Position case definitions must align with current queue configuration.
- No explicit rule for K2 in SPLIT case in some skills; rely on observed patterns from state-prediction-q06-h15.

Current observations and environment feedback always override this skill.