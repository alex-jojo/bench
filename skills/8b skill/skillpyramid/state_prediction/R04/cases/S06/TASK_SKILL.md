# Track State Prediction After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track state and relationship classification (direct, indirect, disconnected) for station pair CD before pressing K2, using track connectivity analysis.

## Possible Strategies
1. **Identify Assigned Pair**: K2 is mapped to CD per inspection_pairs
2. **Check Current Tracks**: Verify CD's presence/absence in the initial track list
3. **Analyze Connectivity**: Determine if C and D are connected via indirect routes using existing tracks
4. **Classify Relationship**: Apply track-relationship-classifier to determine pre-toggle state

## Retrieved Lessons
- **state-prediction-r04-h11** confirms K2 (CD) is indirect in the initial state
- **button-toggle-with-classifier** establishes K2 toggles CD track
- **track-relationship-classifier** validates indirect connections via alternative routes

## Execution Checklist
- **Verify Initial Tracks**: Confirm CD is absent from ["AB", "AC", "AE", "BD", "CE", "DE"]
- **Check Indirect Path**: Confirm C-E-D route exists through existing tracks
- **Classify Relationship**: Output "indirect" as CD has no direct track but is connected via E

## Cautions
- Assumes consistent toggle behavior for K2
- Requires accurate initial track state verification
- Does not account for potential indirect route changes after toggle

Current observations and environment feedback always override this skill.