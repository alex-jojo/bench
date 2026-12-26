# Card Queue Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after a key press based on the inspected color and branch conditions (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the key's inspected color (K1: R, K2: G, K3: B)
2. Locate the two cards of the inspected color in the queue
3. Determine the branch type (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the branch-specific rearrangement rule for the key-color pair
5. Compute the new queue configuration based on the rule

## Retrieved Lessons
- **key-color-branch-rearrangement-pattern**: Provides general framework for permutations based on key, color, and branch conditions
- **state-prediction-q04-h14**: For K3/BOTH_RIGHT, swap first two elements of left half (positions 1-3) with first two of right half (positions 4-6), then move third element of right half to end
- **state-prediction-q04-h20**: Confirms K3/BOTH_RIGHT involves swapping positions 3 ↔ 4 and 5 ↔ 6 in some cases but h14's rule is more specific for this instance

## Execution Checklist
1. **Verify key-color mapping**: K3 inspects color B
2. **Locate B cards**: In current queue [G60, R40, R1, G16, B86, B57], B cards are at positions 5 and 6 (BOTH_RIGHT)
3. **Apply K3/BOTH_RIGHT rule**: 
   - Swap first two of left half (positions 1-2: G60, R40) with first two of right half (positions 4-5: G16, B86)
   - Move third element of right half (position 6: B57) to end (no change)
4. **Compute new queue**: [G16, B86, R1, G60, R40, B57]

## Cautions
- Rules may vary between instances; rely on observed patterns for Q04
- Avoid assuming rules for unobserved key-branch combinations
- Branch determination depends on exact card positions (positions 1-3 vs 4-6)
- The rule from **state-prediction-q04-h14** takes precedence for this specific case

Current observations and environment feedback always override this skill.