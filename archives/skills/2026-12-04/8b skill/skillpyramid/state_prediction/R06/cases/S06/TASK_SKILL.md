# Track Map Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button and classify the inspection pair's connectivity state before the press.

## Possible Strategies
1. Verify initial track configuration against provided state
2. Check direct track presence for inspection pair (CD for K2)
3. Evaluate indirect connectivity through existing tracks
4. Apply button press to toggle inspection pair track
5. Predict resulting track configuration

## Retrieved Lessons
- **Track Toggle Rule**: Pressing K2 toggles the CD track (add if absent, remove if present)
- **Initial State**: CD track is absent in current tracks [AB, AC, AE, BD, CE, DE]
- **Indirect Connectivity Check**: C connected to E (CE), E connected to D (DE) creates indirect path

## Execution Checklist
- **Verify Initial Tracks**: Confirm CD not in [AB, AC, AE, BD, CE, DE]
- **Check Direct Connection**: CD track is absent
- **Evaluate Indirect Path**: 
  - C connected to E (CE)
  - E connected to D (DE)
  - Therefore, indirect path exists
- **Apply Button Press**: K2 toggles CD track (adds it)
- **Predict Final Tracks**: Original tracks + CD

## Cautions
- Ensure no other tracks are modified besides the inspection pair
- Verify indirect paths using current track configuration
- Account for state-dependent toggle effects

Current observations and environment feedback always override this skill.