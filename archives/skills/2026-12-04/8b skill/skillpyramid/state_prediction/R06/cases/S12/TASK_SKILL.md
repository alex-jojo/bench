# Track State Prediction After Button Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map and station pair classification after pressing a button, considering track toggling and connectivity rules.

## Possible Strategies
1. Confirm the current track state for the inspection pair (CD for K2)
2. Apply the toggle rule to determine the post-press track state
3. Classify the pair's relationship based on pre-press track presence and connectivity

## Retrieved Lessons
- **Track Toggle Rule**: Pressing K2 toggles the CD track (removes it if present). 
- **Direct Connection Check**: A direct track between stations overrides indirect paths in classification.
- **Connectivity Evaluation**: Before toggling, check if the inspection pair has a direct track or requires indirect routes.

## Execution Checklist
- **Current Tracks**: AB, AC, AD, BD, BE, CD, CE, DE (CD is present)
- **Button Action**: K2 (CD pair) → removes CD track
- **Pre-Press Classification**: 
  - Direct track exists between C and D → **direct**
  - No need to evaluate indirect paths due to direct track presence

## Cautions
- Assumes inspection pair mappings remain consistent across states
- Direct track presence always overrides indirect connectivity in classification
- Verify initial track observation matches the provided current state

Current observations and environment feedback always override this skill.