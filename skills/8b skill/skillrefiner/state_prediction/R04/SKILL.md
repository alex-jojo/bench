---
name: r04-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Core Rule
Pressing a button toggles the track between its inspection pair stations:
- K1 toggles AB
- K2 toggles CD
- K3 toggles BE

## Relationship Classification
Before pressing:
- **Direct**: Inspection pair track is present
- **Indirect**: Inspection pair track is absent but connected via other tracks
- **Disconnected**: No route exists between inspection pair stations

## Effect Logic
1. **Toggle Operation**: The button press adds the inspection pair track if absent, removes it if present
2. **Connectivity Impact**:
   - Direct → Disconnected (track removed)
   - Disconnected → Direct (track added)
   - Indirect → (track removed/added based on presence, may alter indirect paths)

## Exception Handling
- Conflicting edits to non-inspection-pair tracks (e.g., DE, AC) are considered side effects or data inconsistencies
- When inspection pair is indirect, the toggle may indirectly affect other routes but always targets the inspection pair track

## Example
Pressing K3 (BE) when BE is disconnected:
- Adds BE track (direct connection)
- If BE was indirect, removal may disconnect stations but always toggles BE

## Validation
Compare pre-press state with recorded after-states. If multiple edits occur, prioritize inspection pair track changes. Unresolved conflicts (e.g., R04/H06) are marked as exceptions.