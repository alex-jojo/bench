# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) and classify the connectivity of the CD pair.

## Possible Strategies
1. **Identify Inspection Pair**: Confirm K2 is mapped to CD.
2. **Check Current State**: Determine if CD exists in the current track list.
3. **Toggle Track**: Add CD if it's absent, or remove it if it's present.
4. **Classify Connectivity**: Assess whether CD is direct, indirect, or disconnected.

## Retrieved Lessons
- **Toggle Rule**: K2 toggles the track between C and D (state-prediction-r04-h15).
- **State Dependency**: Button effects depend on track presence (state-prediction-r04-h19).
- **Consistency Assumption**: This instance assumes K2 reliably toggles CD (framework caution).

## Execution Checklist
- **Current Tracks**: AC, AE, BC, BD, BE, CE, DE (CD is absent).
- **Action**: Press K2 (CD) → Add CD (since it's not present).
- **Resulting Tracks**: AC, AE, BC, BD, BE, CE, DE, CD.
- **Connectivity Classification**: CD is direct (track exists between C and D).

## Cautions
- Button effects may vary in other states, but this instance assumes consistent toggling.
- Final track map includes all original tracks plus CD.
- Connectivity classification is based on the presence of the direct track between CD.