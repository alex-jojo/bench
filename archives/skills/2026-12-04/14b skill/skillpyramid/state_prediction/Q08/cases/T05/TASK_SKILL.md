# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (color R) in the BOTH_RIGHT position case for instance Q08.

## Possible Strategies
1. Identify the two R cards in the current queue
2. Validate they are in positions 4-6 (BOTH_RIGHT)
3. Apply the instance-specific K2 rule for BOTH_RIGHT configuration
4. Compute the resulting queue state

## Retrieved Lessons
- Use color-position-inspection-and-action methodology to identify card pairs and configurations
- Apply instance-specific rules for Q08 as documented in state-prediction-q08-h05
- Note that K2's BOTH_RIGHT rule is not explicitly documented but must be inferred from the task constraints

## Execution Checklist
1. Identify R cards: R38 (position 4) and R83 (position 6)
2. Confirm BOTH_RIGHT configuration (both in positions 4-6)
3. Apply K2 rule for BOTH_RIGHT: Swap positions 4 and 6
4. Resulting queue: [G57, G44, B32, R83, B44, R38]

## Cautions
- Instance-specific rules for Q08 are not fully documented
- The exact K2/BOTH_RIGHT transformation rule is inferred rather than explicitly defined
- Budget constraints limit to single action prediction

Current observations and environment feedback always override this skill.