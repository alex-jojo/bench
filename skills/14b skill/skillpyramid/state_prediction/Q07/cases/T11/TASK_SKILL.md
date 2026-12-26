# Q07 K3-BOTH_RIGHT Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects color G) when both G cards are in the right half (positions 4-6) in Instance Q07.

## Possible Strategies
1. Identify G cards in current queue (positions 5 and 6: G4, G24)
2. Apply K3-BOTH_RIGHT rule from state-prediction-q07-h19: swap G cards with position 4
3. Construct new queue by moving position 4 card (R5) to position 6, and G cards to positions 4 and 5

## Retrieved Lessons
- From **state-prediction-q07-h19**: When both G cards are in positions 4-6 (BOTH_RIGHT), pressing K3 swaps them with the card in position 4 (e.g., G28 and G80 move to 4-5, B61 from 4→6)
- From **q07-rearrangement-pattern**: Branch determination must align with current card positions (positions 4-6 for BOTH_RIGHT)

## Execution Checklist
1. Validate current queue: [B94, B63, R23, R5, G4, G24]
2. Confirm G cards are in positions 5 and 6 (BOTH_RIGHT)
3. Apply K3-BOTH_RIGHT rule:
   - New position 4: G4 (from original position 5)
   - New position 5: G24 (from original position 6)
   - New position 6: R5 (from original position 4)
4. Maintain positions 1-3 unchanged: [B94, B63, R23]

## Cautions
- This rule applies only when both G cards are in positions 4-6 (BOTH_RIGHT)
- No evidence for K3-BOTH_RIGHT beyond H19's example
- Assume no external state changes or additional rules

Current observations and environment feedback always override this skill.