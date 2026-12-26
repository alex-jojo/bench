# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) in Instance Q03 based on color inspection and branch-specific permutation rules.

## Possible Strategies
1. Identify the key's inspection color (K1: G, K2: R, K3: B)
2. Locate both cards of the inspection color in the current queue
3. Determine branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply key-specific permutation rule for the identified branch
5. Generate new queue state based on the applied rule

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Provides method to determine branch classification based on color positions
- **state-prediction-q03-h07**: Confirms K2 (R) with SPLIT branch swaps positions 1 ↔ 3
- **state-prediction-q03-h14**: Shows K1 (G) with BOTH_LEFT swaps 1 ↔ 5, K2 (R) with BOTH_RIGHT swaps 2 ↔ 6
- **state-prediction-q03-h17**: Demonstrates K3 (B) with BOTH_LEFT moves position 3 → 5

## Execution Checklist
1. Confirm inspection color for K2 is R (red)
2. Verify both red cards are in positions 1-3 (BOTH_LEFT branch)
3. Apply K2 (R) permutation for BOTH_LEFT branch:
   - Swap positions 1 and 3 (inferred from K2 SPLIT rule and K1 BOTH_LEFT pattern)
4. Update queue state accordingly

## Cautions
- K2's BOTH_LEFT behavior is untested in retrieved skills; this solution infers from K1 and SPLIT patterns
- Permutation rules may vary by instance and require confirmation
- Always verify against current observation and environment feedback

Current observations and environment feedback always override this skill.