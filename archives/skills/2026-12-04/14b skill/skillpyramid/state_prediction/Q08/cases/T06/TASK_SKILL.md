# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Instance Q08 when pressing K2 (R color) with BOTH_RIGHT configuration

## Possible Strategies
1. Identify both R cards in current queue
2. Confirm they occupy positions 4-6 (BOTH_RIGHT)
3. Apply K2's predefined rule for BOTH_RIGHT configuration
4. Calculate resulting queue state

## Retrieved Lessons
- color-position-inspection-and-action: Provides atomic logic for identifying card pairs and configurations
- state-prediction-q08-h05: Demonstrates instance-specific rules for K2/R in SPLIT case
- state-prediction-q08-h16: Shows configuration-based rule application patterns

## Execution Checklist
1. Verify current queue: [G47, G18, B8, R87, R96, B59]
2. Identify R cards: R87 (pos4), R96 (pos5)
3. Confirm BOTH_RIGHT configuration (positions 4-6)
4. Apply K2's rule for BOTH_RIGHT:
   - Swap positions 4 and 5 (R87 ↔ R96)
5. Resulting queue: [G47, G18, B8, R96, R87, B59]

## Cautions
- Rules are instance-specific and must be validated for Q08
- No explicit rule defined for K2/BOTH_RIGHT in retrieved skills
- Assume swap of R cards within right half based on configuration symmetry
- Unconfirmed configurations should be explicitly noted

Current observations and environment feedback always override this skill.