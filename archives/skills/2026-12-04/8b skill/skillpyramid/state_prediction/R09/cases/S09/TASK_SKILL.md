# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity state of an inspection pair based on the pre-press map state.

## Possible Strategies
1. Verify the current existence of the track assigned to the button (BE for K3)
2. Determine if the button press will add or remove the track
3. Analyze pre-press connectivity using existing tracks to classify as direct/indirect/disconnected

## Retrieved Lessons
- The button press toggles the assigned track (BE for K3). Since BE is not currently present, pressing K3 will add it.
- Connectivity classification must be based strictly on the pre-press state. Existing tracks AB, AD, BC, BD, CE, DE provide alternative paths.

## Execution Checklist
- Check current tracks: BE is absent
- Determine toggle action: K3 adds BE track
- Verify pre-press connectivity: B connected to D (BD), D connected to E (DE) creates indirect path
- Classify BE as indirect before press

## Cautions
- Classification is strictly pre-press only. Post-press connectivity with the new track is not considered
- Alternative paths (B-D-E) establish indirect connection despite no direct BE track
- Always verify existing tracks before determining toggle effect

Current observations and environment feedback always override this skill.