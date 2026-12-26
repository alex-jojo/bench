---
name: state-prediction-r01-h13
description: |
  Provisional Skill for Instance H13 with Reuse Reference
---

# Provisional Skill for Instance H13 with Reuse Reference

## Purpose
Execute track modification for inspection pair based on pre-press relationship state using generalized toggle logic for direct/disconnected cases.

## When to Use
When processing button presses for inspection pairs (AB, CD, BE) in trajectory H13, specifically when relationship state requires track addition/removal.

## Inputs / Expected Context
- Current map state with all existing tracks
- Inspection pair assigned to the button (AB, CD, BE)
- Pre-press relationship state of the inspection pair (direct, indirect, disconnected)

## Workflow
1. Identify inspection pair (AB, CD, or BE) based on button pressed.
2. Determine pre-press relationship state:
   - Direct: Track exists between the pair
   - Indirect: No direct track but connected via other stations
   - Disconnected: No route exists between the pair
3. Apply edits using generalized toggle logic:
   - If **direct**: [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove direct track]
   - If **disconnected**: [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add direct track]
   - If **indirect**: [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

## Verification
- For direct/disconnected cases: Confirm track between pair is toggled as per relationship state.
- For indirect cases: Delegate validation to indirect-path-modification skill.

## Constraints / Guardrails
- Direct/disconnected handling strictly follows track-toggle-based-on-relationship logic.
- Indirect path modification remains delegated to separate skill.
- Map modifications preserve all tracks except the inspection pair's direct connection.

## Output
Modified map state with inspection pair's direct track toggled (added/removed) if relationship was disconnected/direct, or indirect path modified if relationship was indirect.
