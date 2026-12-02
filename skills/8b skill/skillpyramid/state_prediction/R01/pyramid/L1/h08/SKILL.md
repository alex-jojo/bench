---
name: track-toggle-classification-reference
description: |
  Delegates track relationship classification and toggle logic to a reusable skill for consistent state analysis
---

# Track Toggle Classification Reference

## Purpose
Delegates track relationship classification and toggle logic to the track-toggle-classification skill for consistent state analysis across all workflows.

## When to Use
- When assessing the state of a track before a button press
- When determining the effect of a button press on connectivity

## Inputs / Expected Context
- Current map state (track presence/absence)
- Inspection pair (e.g., "AB", "CD", "BE")

## Workflow
[reuse skill: track-toggle-classification | when: inspection pair | provides: classification and toggle]
Invoke the classification and toggle logic from the referenced skill to determine the relationship state before the toggle. The referenced skill handles all classification logic and track modification operations.

## Verification
- Confirm the classification aligns with the map state before the press
- Validate the toggle action's effect on track presence through the referenced skill's output

## Constraints / Guardrails
- Relies entirely on the referenced skill's track toggle behavior
- Assumes the same button and relationship always select the same edit
- Does not implement classification logic independently

## Output
- The classification of the inspection pair (direct, indirect, disconnected) before the toggle
- The updated track state after the toggle, as provided by the referenced skill
