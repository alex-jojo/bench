---
name: state-prediction-r01-h14
description: |
  Provisional Skill for Button Actions with Track Toggle Reuse
---

# Provisional Skill for Button Actions with Track Toggle Reuse

## Purpose
Execute button-specific track modifications using a reusable toggle mechanism based on the inspection pair's pre-press relationship state.

## When to Use
When processing button presses (K1, K2, K3) that require modifying tracks according to the inspection pair's connectivity state (direct, indirect, disconnected).

## Inputs / Expected Context
- Current map state with all existing tracks
- Button press (K1, K2, K3) indicating the inspection pair (AB, CD, BE)
- Pre-press relationship state of the inspection pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair (AB, CD, or BE) based on the button pressed.
2. Determine the pre-press relationship state of the inspection pair:
   - Direct: Track exists between the pair
   - Indirect: No direct track, but connected via other stations
   - Disconnected: No route exists between the pair
3. Apply edits using the shared track toggle logic:
   - [reuse skill: track-toggle-based-on-relationship | when: direct or disconnected relationship | provides: modify inspection pair track]
   - For indirect relationships: [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

## Verification
- For direct relationships: Confirm the inspection pair's track is removed via the shared toggle logic.
- For disconnected relationships: Confirm the inspection pair's track is added via the shared toggle logic.
- For indirect relationships: Delegate to indirect-path-modification for validation.

## Constraints / Guardrails
- Relies on the track-toggle-based-on-relationship skill for direct/disconnected case handling.
- Indirect relationship handling remains delegated to a separate skill.
- Track modifications are limited to the inspection pair's direct connection.

## Output
A modified map state with the inspection pair's track either added (disconnected) or removed (direct), preserving all other tracks unchanged.
