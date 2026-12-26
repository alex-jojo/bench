# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Queue-state prediction for instance Q06 when pressing keys K1, K2, or K3, based on the inspected color's branch (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the target color cards based on the key's inspection color (K1: G, K2: B, K3: R).
2. Determine the branch type (BOTH_LEFT, SPLIT, BOTH_RIGHT) by checking the positions of the target color cards.
3. Apply the key-specific rearrangement rule for the identified branch.
4. Compute the new queue order using the derived permutation.

## Retrieved Lessons
- **key-color-branch-rearrangement-rules**: Provides a schema for conditional permutations based on key-branch pairs.
- **state-prediction-q06-h13**: Confirms K3 (R) with BOTH_RIGHT swaps positions 5 and 6.
- **state-prediction-q06-h07**: Reveals K3 (R) with BOTH_LEFT swaps positions 1 and 5.
- **state-prediction-q06-h10**: Shows K3 (R) with SPLIT rearranges as [6,1,2,3,4,5].

## Execution Checklist
1. **Identify target color cards**: For K3, locate both R cards in the current queue.
   - Current queue: `[R15, R39, B78, G99, B25, G55]`
   - R cards at positions 1 and 2 → **BOTH_LEFT** branch.

2. **Apply key-specific rule for K3 (R) with BOTH_LEFT**:
   - Based on **state-prediction-q06-h07**, swap positions 1 and 5.
   - Before: `[R15, R39, B78, G99, B25, G55]`
   - After: `[B25, R39, B78, G99, R15, G55]`

3. **Validate against observed rules**:
   - No conflicting rules for K3 (R) with BOTH_LEFT in retrieved skills.
   - Rule from h07 applies directly to this scenario.

## Cautions
- Rules for K3 with BOTH_LEFT are derived from limited observations (e.g., h07) and may require further validation.
- Avoid assumptions for untested key-branch combinations (e.g., K3 with SPLIT).
- Terminal reward was achieved in h07 using this rule, confirming its correctness for this case.

Current observations and environment feedback always override this skill.