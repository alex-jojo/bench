---
name: state-prediction-r06-h01
description: |
  Classifies pre-press relationships between inspection pairs using track presence and connectivity checks
---

# Button Action and Relationship Classification with Track Connectivity Check

## Purpose
Classifies the pre-press relationship (direct/indirect/disconnected) between inspection pairs based on track presence and connectivity before applying button actions.

## When to Use
- Before pressing any button to determine the initial relationship state of an inspection pair
- When analyzing track modifications' impact on station connectivity

## Inputs / Expected Context
- Current track configuration (set of existing tracks)
- Inspection pair of stations (e.g., "CD")
- Button action to be pressed (e.g., K1, K2, K3)

## Workflow
1. **Identify Inspection Pair**: Extract the station pair from the button's inspection pair mapping (e.g., K2 → "CD").
2. **Check Track Presence**: Use [reuse skill: track-presence-connectivity-check | when: determining pre-press relationships | provides: track presence and connectivity evaluation] to classify the relationship:
   - Direct: Track exists between stations
   - Indirect: No direct track, but connected via other tracks
   - Disconnected: No track or path exists between stations
3. **Record Classification**: Store the relationship state for use in subsequent action analysis.

## Verification
- Confirm classification matches track-presence-connectivity-check results
- Validate against known initial states (e.g., CD being absent and disconnected)

## Constraints / Guardrails
- Only evaluates the inspection pair's relationship, not other tracks
- Assumes tracks are undirected (AB and BA are equivalent)
- Does not simulate button press effects, only pre-press state

## Output
- "direct", "indirect", or "disconnected" classification of the inspection pair's pre-press relationship
