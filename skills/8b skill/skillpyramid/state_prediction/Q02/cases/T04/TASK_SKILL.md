# Predict K3 Rearrangement for BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color R and position case BOTH_RIGHT by applying predefined rearrangement rules.

## Possible Strategies
1. Identify the two R cards in the queue
2. Verify they are positioned in the right half (positions 4-6)
3. Apply the K3 BOTH_RIGHT rule: swap the left R card (position 4) with position 1
4. Generate the next_state by executing the swap

## Retrieved Lessons
- **K3 BOTH_RIGHT Rule**: Swap the left R card (position 4) with position 1 (from state-prediction-q02-h08 and state-prediction-q02-h10)
- **Position Mapping**: Positions are numbered 1-6 from front to back
- **Card IDs**: Only positional swaps are allowed; card IDs remain unchanged

## Execution Checklist
- **Verify Color**: Confirm K3 corresponds to color R (inspection_colors)
- **Position Check**: Ensure both R cards are in positions 4-6 (current queue: R58 at 4, R25 at 6)
- **Apply Rule**: Swap position 4 (R58) with position 1 (G9)
- **Generate Next State**: 
  - Position 1: R58
  - Position 4: G9
  - Other positions remain unchanged

## Cautions
- Ensure the swap follows the exact rule for K3 BOTH_RIGHT (position 1 ↔ position 4)
- Verify the action count is updated (even if the queue appears unchanged)
- This rule applies only to the observed case; untested scenarios may behave differently

Current observations and environment feedback always override this skill.