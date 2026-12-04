# Color-Key Rearrangement Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the inspected color's distribution (BOTH_LEFT, SPLIT, BOTH_RIGHT) and key-specific transformation rules.

## Possible Strategies
1. Identify the inspected color using the inspection_colors map (K1 → G, K2 → B, K3 → R)
2. Locate the two cards of the inspected color in the queue
3. Determine their position case (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the key-specific transformation rule for the identified case
5. Verify against known patterns from state-prediction-q06-h15 and other skills

## Retrieved Lessons
- From **state-prediction-q06-h15**: 
  - K1 (G) in BOTH_LEFT case moves the rightmost green card to position 6
  - K3 (R) in BOTH_RIGHT case swaps the two red cards in positions 4-6
- From **color-distribution-based-rearrangement**: 
  - Transformations are position-specific and vary per key and distribution type
- From **hierarchical-card-rearrangement-framework**: 
  - Key-specific rules must be applied based on observed patterns, avoiding untested cases

## Execution Checklist
1. Confirm the inspected color for K1 is G
2. Identify green cards in the queue: G38 (position 4), G29 (position 6)
3. Verify position case is BOTH_RIGHT (both in positions 4-6)
4. Apply the transformation rule for K1 in BOTH_RIGHT case:
   - Based on patterns from state-prediction-q06-h15 (K1 in BOTH_LEFT), assume a similar position-based swap
   - Swap the two green cards in positions 4 and 6
5. Predict the resulting queue: [B44, R61, R88, G29, B82, G38]

## Cautions
- No explicit rule is documented for K1 in BOTH_RIGHT case in the provided skills
- Assumptions are made based on patterns from similar cases (e.g., K1 in BOTH_LEFT)
- Avoid applying rules for untested cases (e.g., K1 in SPLIT)
- Always verify against the latest environment feedback

Current observations and environment feedback always override this skill.