---
name: state-prediction-r01-h16
description: |
  Skill: K3's Rule for BE Relationship (with shared toggle logic)
---

# K3's Rule for BE Relationship

## Purpose
Apply track modifications to the BE inspection pair using a shared toggle pattern for direct/disconnected states and delegated logic for indirect cases.

## When to Use
When the K3 button is pressed and the BE inspection pair's relationship needs modification according to predefined rules.

## Inputs / Expected Context
- Current map state with all existing tracks
- Inspection pair BE assigned to K3
- Pre-press relationship state of BE (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair as BE (K3).
2. Determine the pre-press relationship state of BE:
   - Direct: Track BE exists
   - Indirect: No direct BE track but connected via other stations
   - Disconnected: No route between B and E
3. Apply edits using the shared track toggle logic:
   - [reuse skill: track-toggle-based-on-relationship | when: direct or disconnected relationship | provides: toggle BE track]
   - [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

## Verification
- For direct/disconnected relationships: Confirm BE track is toggled (removed if direct, added if disconnected) via the shared skill.
- For indirect relationships: Delegate to indirect-path-modification skill for validation.

## Constraints / Guardrails
- Only applies to BE inspection pair (K3).
- Direct/disconnected edits use the shared toggle pattern.
- Indirect path modifications remain delegated to a separate skill.

## Output
A modified map state with BE track toggled (added/removed) based on relationship state via shared logic, or indirect path modified as needed.
