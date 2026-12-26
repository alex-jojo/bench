# Track Toggle K2 Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (which toggles CD track presence) and classify the CD pair state before the press

## Possible Strategies
Toggle CD track presence based on inspection pair mapping, preserving all other tracks. Verify current CD status before toggling.

## Retrieved Lessons
- "track-toggle-inspection-pair": Toggle track presence between assigned inspection pair stations (CD for K2)
- "state-prediction-r11-h11": K2 toggles CD track presence, removing it if present and adding if absent

## Execution Checklist
1. Confirm current track state contains CD (present)
2. Toggle CD track: remove it (since it's present)
3. Maintain all other tracks unchanged
4. Classify CD pair before press: direct (track exists)

## Cautions
Same button may have different effects in different states, requires verification of current track status before toggling. Some retrieved skills suggest potential anomalies but the core toggle logic remains consistent.

Current observations and environment feedback always override this skill.