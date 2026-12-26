# Track Relationship Classification Before Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines the relationship between station pairs (direct, indirect, or disconnected) before a button press by analyzing the current track state and connectivity.

## Possible Strategies
1. Identify the target track from inspection_pairs (K1 → AB)
2. Check current track existence (AB is present)
3. Classify AB relationship using track relationship analysis
4. Confirm classification aligns with trajectory examples

## Retrieved Lessons
- **state-prediction-r04-h11**: K1 (AB) is direct when track exists
- **track-toggle-connectivity-classification**: Classification is based solely on pre-toggle map state
- **button-toggle-with-classifier**: Requires track-relationship-classifier for accurate connectivity assessments

## Execution Checklist
- Verify AB track is present in current configuration
- Confirm no conflicting track modifications are in progress
- Ensure classification is based strictly on pre-toggle state
- Validate indirect paths through other tracks (AC/AD/BC/BD)

## Cautions
- Assumes inspection_pairs consistently map to same track
- Requires accurate initial track state observation
- Classification is unaffected by button effects (toggling)
- Indirect paths require at least one alternative route (e.g., A-C-B or A-D-B)

Current observations and environment feedback always override this skill.