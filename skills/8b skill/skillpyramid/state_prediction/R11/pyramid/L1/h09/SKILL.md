---
name: state-prediction-r11-h09
description: |
  Determines the effect of pressing K3 (BE) by evaluating pre-press connectivity and applying the appropriate track toggle.
---

## Purpose
Determines the effect of pressing K3 (BE) by evaluating pre-press connectivity and applying the appropriate track toggle.

## When to Use
- When evaluating the impact of pressing K3 (BE) on the map state.
- When determining whether the BE track should be added or removed based on connectivity.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair "BE".
- Map state (stations and existing tracks).

## Workflow
1. [reuse skill: track-relationship-classifier | when: evaluating B-E connectivity | provides: direct/indirect/disconnected classification]
2. Based on the classification:
   - **Indirect**: Toggle BE (remove, no change to connectivity).
   - **Disconnected**: Toggle BE (add, creates direct connection).
   - **Direct**: Toggle BE (remove, breaks direct connection).

## Verification
- Confirm the classification matches the current map state.
- Validate that the toggle action aligns with the classification (add/remove BE appropriately).

## Constraints / Guardrails
- Relies on the accuracy of the track-relationship-classifier for connectivity analysis.
- Assumes undirected tracks (BE = EB).
- Does not account for future track changes (only pre-press state).

## Output
- "direct" if BE track exists.
- "indirect" if B and E are connected via other tracks.
- "disconnected" if no path exists between B and E.
