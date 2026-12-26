# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Red) when both cards are in the left half (BOTH_LEFT) using position-based rearrangement rules.

## Possible Strategies
1. Verify the target color (R) is in BOTH_LEFT positions (1-3)
2. Apply the atomic position-based rearrangement rule for BOTH_LEFT: move both R cards to the right half (positions 4-6)
3. Predict the resulting queue configuration

## Retrieved Lessons
- Use the atomic position-based-card-rearrangement skill for BOTH_LEFT case (move both cards to right half)
- K3 maps to color R with specific movement rules for BOTH_LEFT
- Ensure the same key-case pair follows consistent rearrangement logic

## Execution Checklist
- Confirm both R cards (R30 and R17) are in positions 1-3
- Apply rule: move both R cards to positions 4-6
- Maintain queue ID preservation
- Verify no budget exhaustion

## Cautions
- Ensure position case verification before action
- Account for fixed queue ID preservation
- Avoid applying rules beyond defined cases
- Monitor action budget consumption

Current observations and environment feedback always override this skill.