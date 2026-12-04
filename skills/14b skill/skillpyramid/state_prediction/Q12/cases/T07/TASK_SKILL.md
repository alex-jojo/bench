# Color-Configuration Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the spatial arrangement (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the key's assigned color cards.

## Possible Strategies
1. Identify target color cards for the pressed key (K3 → R)
2. Classify position case (BOTH_RIGHT for R cards in positions 4-6)
3. Apply configuration-specific rule from observed patterns:
   - For K3 (R) with BOTH_RIGHT, rotate the right half (positions 4-6) left once (based on similar rules for K1-BOTH_RIGHT)

## Retrieved Lessons
- From `state-prediction-q12-h16`: K3 (R) with BOTH_LEFT swaps R cards and shifts adjacent cards
- From `state-prediction-q12-h19`: K1 (B) with BOTH_RIGHT rotates right half left once
- From `color-configuration-based-queue-rearrangement-framework`: Configuration-specific rules must be applied consistently for each key-color pair

## Execution Checklist
1. Confirm inspection color mapping: K3 → R
2. Locate R cards in current queue: R12 (position 4), R95 (position 6)
3. Verify position case: BOTH_RIGHT (both R cards in positions 4-6)
4. Apply rule: Rotate right half (positions 4-6) left once
   - Original right half: [R12, G21, R95]
   - Rotated left once: [G21, R95, R12]
5. Construct new queue: [G76, B60, B41, G21, R95, R12]

## Cautions
- Rules are instance-specific and may not generalize across different key-color mappings
- Position case determination must be precise to avoid misapplying rules
- Unobserved configurations (e.g., K3 with SPLIT R cards) require further testing

Current observations and environment feedback always override this skill.