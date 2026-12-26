---
name: k3-be-relationship-edit
description: |
  Modify BE track based on B-E relationship state
---

# K3 Button Action for BE Inspection Pair

## Purpose
Modify the BE track or connected tracks based on the pre-press relationship between B and E stations

## When to Use
When pressing button K3 (inspection pair BE) and needing to determine the track edit operation

## Inputs / Expected Context
- Current track map state
- Relationship status between B and E (direct, indirect, disconnected)

## Workflow
1. Check if B and E have a direct track connection (BE exists):
   - If yes, remove the BE track
2. Check if B and E have an indirect connection (connected via other stations):
   - If yes, add the BE track
3. Check if B and E are disconnected (no path exists):
   - If yes, remove a track connected to either B or E (e.g., AD for A)

## Verification
- Direct relationship: BE track is removed from the map
- Indirect relationship: BE track is added to the map
- Disconnected relationship: A track connected to B or E is removed from the map

## Constraints / Guardrails
- Only applies to K3 button and BE inspection pair
- Does not modify tracks unrelated to B or E
- Relationship status must be determined before button press

## Output
- Modified track map with BE track added/removed or connected track removed based on pre-press relationship

[reuse skill: k3-be-relationship-edit | when: K3 button press | provides: BE track modification logic]
