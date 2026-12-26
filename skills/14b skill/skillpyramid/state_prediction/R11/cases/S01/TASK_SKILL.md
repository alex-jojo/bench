# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for railway track configuration after a K2 button press, considering inspection pair CD relationship classification

## Possible Strategies
1. Analyze current track configuration to determine CD relationship status
2. Apply rule: When CD is direct (track exists), pressing K2 removes a track connected to D (specifically AD based on observed patterns)
3. Compute resulting track state by removing AD from the current configuration

## Retrieved Lessons
- From state-prediction-r11-h05: When K2 is pressed and CD is direct, AD is removed (observed in trajectory H05 step 3)
- From state-prediction-r11-h19: Consistent pattern of AD removal when CD is direct (observed in trajectory H19 step 1)
- From state-prediction-r11-h15: Additional confirmation of AD removal when CD is direct (observed in trajectory H15 step 2)

## Execution Checklist
1. Verify current tracks include CD (direct relationship)
2. Confirm AD is present in current tracks
3. Remove AD from the track list
4. Maintain all other tracks unchanged

## Cautions
- Rule patterns are based on observed trajectories but not explicitly stated in rule tables
- Relationship classification depends on exact track configuration
- Same action may have different effects in different states (though AD removal is consistently observed for K2 when CD is direct)
- No explicit rule table provided, relying on pattern recognition from multiple trajectories

Current observations and environment feedback always override this skill.