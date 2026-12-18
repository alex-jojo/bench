# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map configuration and relationship classification after pressing a button, considering inspection pair toggling and track connectivity rules.

## Possible Strategies
1. Verify current track existence for the inspection pair (BE)
2. Apply toggle operation (remove BE since it exists)
3. Analyze connectivity for the inspection pair before and after the change

## Retrieved Lessons
- Use toggle operation for inspection pairs (state-prediction-r05-h12)
- Analyze direct/indirect/disconnected relationships (state-prediction-r05-h04)
- Validate connectivity through alternative routes (state-prediction-r05-h15)

## Execution Checklist
- Check if BE track exists in current map (yes)
- Apply toggle operation: remove BE
- Verify pre-press relationship classification (direct)
- Confirm post-press track configuration (BE removed)

## Cautions
- Assumes consistent button behavior across states
- Requires accurate initial observation of track configuration
- Connectivity analysis must consider all possible alternate routes

Current observations and environment feedback always override this skill.