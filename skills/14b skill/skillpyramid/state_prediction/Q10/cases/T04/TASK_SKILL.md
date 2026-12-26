# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-queue-state-prediction for tasks involving key presses that rearrange cards based on color configuration.

## Possible Strategies
1. Identify target color cards based on the inspection key (K1=G, K2=B, K3=R)
2. Classify position case (BOTH_LEFT/SPLIT/BOTH_RIGHT)
3. Apply key-specific rearrangement rule for the identified case
4. Generate new queue state based on rule

## Retrieved Lessons
- **key-driven-color-configuration-rearrangement**: Provides abstract framework for color-based queue rearrangement
- **state-prediction-q10-h04**: Contains specific Q10 instance rules for K1 and position cases
- **state-prediction-q10-h15**: Confirms K1 (G) - BOTH_LEFT rule moves both green cards to positions 2 and 3, and brings card from position 6 to position 1

## Execution Checklist
1. **Color Inspection**: Confirm K1 inspects color G (green)
2. **Configuration Detection**: Verify both green cards are in positions 1-3 (BOTH_LEFT)
3. **Rule Application**: Apply K1 (G) - BOTH_LEFT rule from state-prediction-q10-h15:
   - Move green cards to positions 2 and 3
   - Bring card from position 6 to position 1
4. **State Update**: Construct new queue with:
   - Position 1: Card from original position 6 (B41)
   - Positions 2-3: Green cards (G24, G35)
   - Positions 4-6: Remaining cards (R31, B82, R58)

## Cautions
- Rule application assumes consistent behavior across instances
- Requires explicit rule definitions for all key-case combinations
- May fail without complete rule tables for all configurations

Current observations and environment feedback always override this skill.