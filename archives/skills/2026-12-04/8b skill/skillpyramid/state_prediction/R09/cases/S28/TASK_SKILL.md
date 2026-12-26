# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity of the assigned station pair before the press.

## Possible Strategies
1. Identify the track associated with the pressed button (K2 → CD).
2. Check if the track exists in the current state (CD is absent).
3. Determine the pre-press connectivity of the inspection pair (CD) using existing tracks.
4. Classify as direct (explicit track exists), indirect (connected via other tracks), or disconnected (no path exists).

## Retrieved Lessons
- **button-press-track-toggle-and-connectivity-classification**: Use pre-press state to predict post-press connectivity. Only the button's assigned track is toggled; other tracks remain unchanged. Direct connections require an explicit track, not just a route.

## Execution Checklist
- **Verify current tracks**: Confirm CD is absent from the initial state.
- **Check connectivity**: 
  - C is connected to B (BC) and E (CE).
  - D is connected to B (BD) and E (DE).
  - C and D are indirectly connected via B (C-B-D) or E (C-E-D).
- **Classify**: Since no direct CD track exists but indirect paths exist, classify as **indirect**.

## Cautions
- Classification is strictly based on pre-press state, not post-press outcomes.
- Indirect connections require alternative paths (e.g., C-B-D or C-E-D).
- The same button may toggle different tracks in different states.

Current observations and environment feedback always override this skill.