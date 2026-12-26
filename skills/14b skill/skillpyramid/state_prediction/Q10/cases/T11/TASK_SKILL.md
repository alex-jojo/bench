# Key-Driven Queue Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after a key press (K1/K2/K3) by applying key-specific rearrangement rules based on the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's cards.

## Possible Strategies
1. Identify the target color using the inspection key (K1: G, K2: B, K3: R)
2. Locate the two cards of the target color in the queue
3. Determine their spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the key-specific rule for that configuration
5. Compute the new queue state based on the rule

## Retrieved Lessons
- **state-prediction-q10-h04**: Confirmed that K1 (G) with BOTH_RIGHT configuration swaps the green cards to positions 5 and 6, while the card at position 5 moves to position 4.
- **state-prediction-q10-h10**: Observed that pressing K1 on a queue with green cards in positions 4 and 6 (BOTH_RIGHT) results in swapping the green cards to positions 5 and 6, with the card from position 5 moving to position 4.

## Execution Checklist
1. **Identify Target Color**: K1 inspects color G.
2. **Locate Green Cards**: In the current queue [B73, R34, R88, G89, B32, G21], green cards are at positions 4 (G89) and 6 (G21).
3. **Determine Configuration**: Both green cards are in positions 4-6 → BOTH_RIGHT.
4. **Apply Rule for K1 (G) - BOTH_RIGHT**:
   - Swap the green cards to positions 5 and 6.
   - Move the card from position 5 (B32) to position 4.
5. **Compute New Queue**:
   - Position 4: B32 (from position 5)
   - Position 5: G89 (from position 4)
   - Position 6: G21 (unchanged)

## Cautions
- Rules are specific to key/configuration pairs and may vary across instances.
- Conflicting examples exist for K1 (G) rules (e.g., H14 vs. H10). Use the most consistent rule observed (H10).
- Ensure the configuration detection is accurate to apply the correct rule.

Current observations and environment feedback always override this skill.