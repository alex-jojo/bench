# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity state of an inspection pair based on the pre-press map configuration.

## Possible Strategies
1. Verify the presence/absence of the track assigned to the button (K3 → BE) in the current map state.
2. Toggle the BE track (remove if present, add if absent) as per the button press.
3. Classify the BE pair's connectivity state **before** the press using the original track configuration.

## Retrieved Lessons
- **Toggling Logic**: The button press always modifies only the track assigned to it (BE for K3). All other tracks remain unchanged.
- **Connectivity Classification**: 
  - **Direct**: A direct track exists between the pair (e.g., BE is present).
  - **Indirect**: No direct track, but stations are connected via other tracks (e.g., B-C-E).
  - **Disconnected**: No path exists between the stations.

## Execution Checklist
- **Pre-Press Verification**: Confirm BE track exists in current tracks (`before` list contains "BE").
- **Classification Decision**: 
  - Since BE is present, classify as **direct** (per definition: "a track joins the two stations, even if another route also exists").
- **Post-Press Prediction**: BE track will be removed after pressing K3.

## Cautions
- Classification is strictly based on the **pre-press state**, not post-press outcomes.
- Ensure no other tracks are modified during analysis (only BE is toggled).
- If BE were absent, check for indirect paths (e.g., B-C-E or B-D-E).

Current observations and environment feedback always override this skill.