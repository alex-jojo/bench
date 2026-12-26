---
name: track-toggle-based-on-relationship
description: |
  Toggle track between inspection pair based on pre-press relationship state
---

# Track Toggle Based on Relationship State

## Purpose
Determine whether to add or remove a track between the inspection pair's stations based on their pre-press connectivity state (direct, indirect, disconnected).

## When to Use
When a button press is triggered and the inspection pair's relationship needs to be modified according to predefined rules.

## Inputs / Expected Context
- Current map state with all existing tracks
- Inspection pair assigned to the button (AB, CD, BE)
- Pre-press relationship state of the inspection pair (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair (AB, CD, or BE) based on the button pressed.
2. Determine the pre-press relationship state of the inspection pair:
   - Direct: Track exists between the pair
   - Indirect: No direct track, but connected via other stations
   - Disconnected: No route exists between the pair
3. Apply the following edits:
   - If **direct**: Remove the direct track between the pair
   - If **disconnected**: Add the direct track between the pair
   - If **indirect**: [reuse skill: track-toggle-based-on-relationship | when: indirect relationship | provides: modify indirect path]

## Verification
- For direct relationships: Confirm the track between the pair is removed.
- For disconnected relationships: Confirm the track between the pair is added.
- For indirect relationships: Delegate to the same skill for validation.

## Constraints / Guardrails
- This skill only handles direct and disconnected relationship states.
- Indirect relationship handling is delegated to this same skill.
- Track addition/removal applies only to the inspection pair's direct connection, not auxiliary tracks.

## Output
A modified map state with the track between the inspection pair either added (disconnected) or removed (direct), preserving all other tracks unchanged.
