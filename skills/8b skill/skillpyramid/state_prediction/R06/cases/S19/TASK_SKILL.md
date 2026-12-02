# Track Connectivity Prediction Before Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the connectivity classification (direct, indirect, disconnected) of a station pair before pressing a button, considering current track configuration and indirect routes.

## Possible Strategies
1. Check if the direct track between the inspection pair exists in the current map
2. If not, evaluate indirect connectivity through intermediate stations
3. Apply toggle rules to predict post-press state changes

## Retrieved Lessons
- **Track Toggle Mechanics**: Pressing K2 toggles the CD track (state-prediction-r06-h12)
- **Connectivity Evaluation**: Indirect paths are determined by existing tracks (state-prediction-r06-h16)
- **Classification Framework**: Direct tracks override indirect paths (track-toggle-and-connectivity-classification)

## Execution Checklist
1. **Verify Direct Track**: Confirm CD track is absent from initial tracks ["AB", "AC", "AD", "BC", "BD", "CE", "DE"]
2. **Evaluate Indirect Paths**: 
   - Check if C and D share common connections: 
     - C connects to A/B/E (AC, BC, CE)
     - D connects to A/B/E (AD, BD, DE)
   - Identify valid paths: 
     - C-A-D (AC + AD)
     - C-B-D (BC + BD)
3. **Classify Relationship**: Since no direct track exists but indirect paths are present → **indirect**

## Cautions
- Assumes stable track configuration before the press
- Does not account for potential indirect route changes from other track toggles
- Classification is based solely on pre-press state

Current observations and environment feedback always override this skill.