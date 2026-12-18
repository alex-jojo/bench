---
name: state-prediction-r11-h18
description: |
  Determines the pre-press relationship for K3 (BE) inspection pair and applies the button action based on track state.
---

## Purpose
Determines the pre-press relationship classification (direct/indirect/disconnected) for the K3 (BE) inspection pair and applies the button action to toggle the BE track.

## When to Use
- When evaluating the effect of pressing K3 (BE) on the track map.
- Before executing a button press to determine the pre-press relationship state.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair "BE".
- Map state (stations and existing tracks).

## Workflow
1. [reuse skill: track-relationship-classifier | when: pre-press state | provides: relationship classification]
   - Classify the pre-press relationship between B and E using the track-relationship-classifier.
2. **If BE track is absent**:
   - Classify as "indirect" (connected through other tracks like CD or CE).
   - Apply K3 action: **Add** the BE track.
3. **If BE track is present**:
   - Classify as "direct".
   - Apply K3 action: **Remove** the BE track.
4. **If no path exists**:
   - Classify as "disconnected".
   - Apply K3 action: **Add** the BE track (as no direct/indirect path exists).

## Verification
- Confirm the pre-press relationship classification matches the current map state.
- Validate that the K3 action correctly toggles the BE track based on its absence/presence.

## Constraints / Guardrails
- Only evaluates the current map state; does not modify tracks during classification.
- Assumes undirected tracks (BE = EB).
- Does not account for future track changes (only pre-press state).

## Output
- Updated track configuration after applying K3 action.
- Relationship classification ("direct", "indirect", or "disconnected") for the BE inspection pair.
