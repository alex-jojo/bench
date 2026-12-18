---
name: r11-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Core Rule
For each button press:
1. **K1 toggles AB**: If AB exists (direct), remove it; if absent (disconnected/indirect), add it.
2. **K2 toggles CD**: If CD exists (direct), remove it; if absent (disconnected/indirect), add it.
3. **K3 toggles BE**: If BE exists (direct), remove it; if absent (disconnected/indirect), add it.

## Exception Handling
When the direct track is absent but indirect connectivity exists:
- **K3 may target tracks connected to B or E** (e.g., CE, AE) based on contextual state. This behavior is unresolved and may vary.

## Pre-Press Relationship Classification
- **Direct**: Inspection pair stations have a direct track.
- **Indirect**: Stations are connected via other tracks.
- **Disconnected**: No route connects the stations.

## Effect Application
- Only the inspection pair's track (AB/CD/BE) is directly toggled.
- Other tracks remain unchanged unless explicitly modified by the button's action (e.g., K3 removing CE in R11/H03).

## Key Observations
- **R11/H01**: K3 toggles BE directly when present, removes it when absent.
- **R11/H03**: K3 removes CE (non-inspection track) when BE is absent, indicating potential indirect targeting.
- **R11/H13**: K3 removes CE (connected to E) when BE is indirectly connected.
- **R11/H16**: K1 toggles AB directly, overriding indirect paths.
- **R11/H18**: K2 toggles CD directly, ignoring indirect connections.

Confidence: 0.75