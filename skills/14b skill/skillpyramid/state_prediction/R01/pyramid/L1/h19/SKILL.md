---
name: state-prediction-r01-h19
description: |
  **Skill: Pressing K2 (CD) modifies tracks based on CD relationship state using a reusable toggle pattern.**
---

# Pressing K2 (CD) to Modify Tracks Based on Relationship State

## Purpose
Modify tracks between stations C and D based on their pre-press relationship state (direct, indirect, disconnected) using a shared toggle logic.

## When to Use
When K2 is pressed and the CD relationship needs adjustment according to predefined rules.

## Inputs / Expected Context
- Current map state with all existing tracks
- Inspection pair CD assigned to K2
- Pre-press relationship state of CD (direct, indirect, disconnected)

## Workflow
1. Identify the inspection pair CD based on K2 being pressed.
2. Determine the pre-press relationship state of CD:
   - Direct: Track exists between C and D
   - Indirect: No direct track, but connected via other stations
   - Disconnected: No route exists between C and D
3. Apply the following edits:
   - If **direct**: [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track between inspection pair]
   - If **disconnected**: [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track between inspection pair]
   - If **indirect**: [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

## Verification
- For direct relationships: Confirm the CD track is removed via [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track between inspection pair]
- For disconnected relationships: Confirm the CD track is added via [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track between inspection pair]
- For indirect relationships: Delegate to [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path] for validation.

## Constraints / Guardrails
- Direct and disconnected modifications are handled via the shared track-toggle-based-on-relationship skill.
- Indirect modifications require delegation to indirect-path-modification.
- Only the CD inspection pair is targeted by this skill.

## Output
A modified map state with the CD track either added (disconnected), removed (direct), or indirect paths modified, preserving all other tracks unchanged.
