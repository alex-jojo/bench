# Color-Branch Rearrangement Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) by applying deterministic permutation rules based on the spatial distribution (BOTH_LEFT, SPLIT, or BOTH_RIGHT) of the inspected color's cards.

## Possible Strategies
1. **Identify Branch**: Determine the spatial distribution of the two cards of the inspected color (BOTH_LEFT, SPLIT, or BOTH_RIGHT).
2. **Apply Key-Specific Transformation**: Use the permutation rule for the selected key and branch.
3. **Generate New State**: Rearrange the queue based on the rule and return the new state.

## Retrieved Lessons
- **color-branch-rearrangement-strategy**: Provides the abstract framework for identifying branches and applying key-specific rules.
- **state-prediction-q02-h06**: Demonstrates K3's behavior for BOTH_LEFT (e.g., moving the first non-R card in the left half to the front and shifting R cards right).
- **state-prediction-q02-h03**: Shows K3's rule for BOTH_LEFT as swapping R cards and moving them to the front, with the third card shifting to the front if applicable.
- **state-prediction-q02-h14**: Illustrates K3's rule for BOTH_LEFT as swapping the first two R cards.

## Execution Checklist
1. **Locate Target Color Cards**: Identify the two cards of the inspected color (R for K3).
2. **Determine Position Case**: Check if both cards are in positions 1-3 (BOTH_LEFT), 4-6 (BOTH_RIGHT), or split (one in each half).
3. **Apply Rule for Key and Case**:
   - For **K3 (R)** and **BOTH_LEFT**:
     - Move the first non-R card in the left half (positions 1-3) to the front, then shift the R cards to the right.
     - If the first non-R card is already at the front (e.g., B39), the queue remains unchanged.
4. **Generate New State**: Apply the rule to the original queue and return the new state.

## Cautions
- The exact rules for key-color-branch combinations may vary and are derived from limited examples. Unobserved cases (e.g., K3 with split R cards) may not be fully validated.
- The rule for K3's BOTH_LEFT case may involve moving the first non-R card in the left half to the front, which could result in no change if the non-R card is already at the front.
- Always verify the rule against the current queue to avoid misapplication.

Current observations and environment feedback always override this skill.