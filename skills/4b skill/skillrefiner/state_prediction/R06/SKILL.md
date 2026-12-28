---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules
When the pre-press relationship of an inspection pair is 'disconnected', the button adds the track between the pair. When 'direct', it removes the track. If the relationship is 'indirect', the button adds the track. However, exceptions exist where the action may modify tracks connected to the inspection pair's stations (e.g., adding DE for K2 when C-D is disconnected). The same button and relationship always select the same edit, but the effect may depend on the map state.

## Key observations
- K3 (BE) toggles BE's presence: add when disconnected, remove when direct (R06/H15, H17, H18).
- K2 (CD) sometimes adds DE (when C-D is disconnected, R06/H19) or removes AC (when C-D is indirect, R06/H03).
- K1 (AB) consistently adds AB when disconnected (R06/H02, H05) or removes it when direct (R06/H18).
- The action may target tracks connected to the inspection pair's stations, not just the pair itself (e.g., R06/H03 removes AC, R06/H19 adds DE).

## Conflicts and resolutions
- R06/H19: K2 (CD) adds DE when C-D is disconnected, contradicting the inspection pair rule. This suggests the action may depend on other tracks in the map state.
- R06/H03: K2 (CD) removes AC (connected to C) when C-D is indirect, indicating the edit may target tracks connected to the inspection pair's stations.

## Unresolved cases
- When the inspection pair is indirect, the button may add the track (R06/H08) or modify other tracks (R06/H13).
- The same button may have different effects in different states (R06/H16).