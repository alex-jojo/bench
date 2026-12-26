# Card Queue Prediction for K3 Press (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects color R) when the branch type is BOTH_RIGHT, based on predefined rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the current queue
2. Confirm their positions are in the right half (positions 4-6)
3. Apply the K3/BOTH_RIGHT rearrangement rule (swap positions 1 ↔ 6)
4. Construct the new queue state based on the rule

## Retrieved Lessons
- From `card-position-rearrangement`: Branch type determination and key-specific rearrangement patterns
- From `state-prediction-q12-h03`: K3/BOTH_RIGHT uses the rule "Swap positions 1 ↔ 6"
- From `state-prediction-q12-h05`: Confirmed K3/BOTH_LEFT transformation pattern

## Execution Checklist
1. [Current Queue] G76 B60 B41 R12 G21 R95
2. [Inspection Color] R (K3)
3. [R Cards] R12 (position 4), R95 (position 6)
4. [Branch Type] BOTH_RIGHT (both R cards in positions 4-6)
5. [Apply Rule] Swap positions 1 ↔ 6
   - Position 1: G76 → Position 6
   - Position 6: R95 → Position 1
6. [New Queue] R95 B60 B41 R12 G21 G76

## Cautions
- Rule "Swap positions 1 ↔ 6" applies regardless of card content, even if it moves an R card to the left half
- This rule is specific to K3/BOTH_RIGHT and may not apply to other keys/branches
- Always verify branch type before applying rules

Current observations and environment feedback always override this skill.