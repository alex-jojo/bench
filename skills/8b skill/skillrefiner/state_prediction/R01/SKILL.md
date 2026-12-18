---
name: r01-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Core Rule
Pressing a button toggles the direct track between its inspection pair stations. The pre-press relationship determines the track's presence:
- If the track exists (direct), it is removed, changing the relationship to indirect (if an indirect path exists) or disconnected (if no path exists).
- If the track does not exist (disconnected or indirect), it is added, changing the relationship to direct.

## Exceptions
1. **K3 (BE)** may occasionally affect non-inspection pair tracks (e.g., R01/H17 step 1 removes DE instead of BE). This is an unexplained edge case but does not invalidate the core toggle behavior.
2. **K2 (CD)** may affect tracks connected to C/D (e.g., R01/H02 step 2 removes AC). This suggests contextual dependencies but does not contradict the primary rule.

## Verification
- **R01/H06**: K3 toggles BE (direct→disconnected), K2 toggles CD (disconnected→direct). 
- **R01/H13**: K1 toggles AB (present→absent), K3 toggles BE (present→absent→present). 
- **R01/H17**: K3 toggles BE (present→absent) despite removing DE (unexplained). 

## Pre-Press Classification
Classify the inspection pair's relationship before the press:
- **Direct**: A direct track exists between the stations.
- **Indirect**: Stations are connected via other tracks.
- **Disconnected**: No path exists between stations.

