# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, or K3) based on the inspection color's position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) and known rearrangement rules.

## Possible Strategies
1. Identify the two cards of the inspection color in the queue
2. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. Apply the corresponding rearrangement rule for the key and case
4. Update the queue state based on the observed patterns from Q09 trajectories

## Retrieved Lessons
- **swap-cards-across-halves-based-on-color-position** provides the core mechanism for repositioning cards between queue halves based on inspection color distribution.
- **state-prediction-q09-h13** demonstrates that pressing K1 with both R cards in the right half (BOTH_RIGHT) results in the first three cards moving to the end of the queue.
- **state-prediction-q09-h06** shows that color-specific rules must be applied after detecting the position case.

## Execution Checklist
1. **Identify inspection color**: Based on the pressed key (K1: R, K2: B, K3: G)
2. **Locate both cards of the inspection color** in the current queue
3. **Determine position case**:
   - BOTH_LEFT if both cards are in positions 1–3
   - BOTH_RIGHT if both cards are in positions 4–6
   - SPLIT if one card is in positions 1–3 and the other in 4–6
4. **Apply case-specific rule**:
   - For **K1 (R) with BOTH_RIGHT**: Move the first three cards to the end of the queue
5. **Update queue state** based on the applied rule

## Cautions
- Rearrangement rules may vary between instances and must be validated against observed trajectories
- Position case determination must be precise to avoid incorrect rule application
- Assumes consistent rules for the same key/case combination across instances
- Untested scenarios (e.g., K1 with SPLIT or BOTH_LEFT) should be treated as unknown

Current observations and environment feedback always override this skill.