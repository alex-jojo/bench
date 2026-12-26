---
name: state-prediction-r01-h09
description: |
  Provisional Skill for Trajectory H09 with Reuse
---

# Provisional Skill for Trajectory H09

## Purpose
Execute button actions (K1, K2, K3) that modify tracks based on the inspection pair's pre-press relationship state (direct, indirect, disconnected).

## When to Use
When a button press is triggered and the inspection pair's relationship state needs to be modified according to predefined rules.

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
3. [reuse skill: track-toggle-based-on-relationship | when: button press and relationship state | provides: toggle inspection pair track for direct/disconnected states or delegate indirect path modification]

## Verification
- For direct relationships: Confirm the track between the pair is removed via the track-toggle-based-on-relationship skill.
- For disconnected relationships: Confirm the track between the pair is added via the track-toggle-based-on-relationship skill.
- For indirect relationships: Validate through the indirect-path-modification skill's verification process via the track-toggle-based-on-relationship skill.

## Constraints / Guardrails
- This skill relies on the track-toggle-based-on-relationship skill for core logic.
- Indirect relationship handling is delegated to the indirect-path-modification skill through the track-toggle-based-on-relationship skill.
- Track modifications apply only to the inspection pair's direct connection unless otherwise specified.

## Output
A modified map state with the track between the inspection pair either added (disconnected) or removed (direct), preserving all other tracks unchanged.
