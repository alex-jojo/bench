---
name: state-prediction-r08-h13
description: |
  Identifies consistent button edits based on inspection pair relationships, leveraging a reusable skill for relationship-based track edits.
---

# State Prediction for Button Edits

## Purpose
Identifies consistent button edits based on inspection pair relationships, leveraging a reusable skill for relationship-based track edits.

## When to Use
When analyzing button presses (K1/K2/K3) and their associated inspection pairs (AB/CD/BE) to determine track modifications.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state
- Relationship type (direct/indirect/disconnected)

## Workflow
1. Analyze inspection pair's pre-press relationship:
   - For K1 (AB): Pre-press is indirect (connected via D), so add AB track.
   - For K2 (CD): Pre-press is direct (CD present), so remove CD track.
   - For K3 (BE): Pre-press is direct (BE present), so [reuse skill: relationship-analyzer | when: BE | provides: determine relationship and apply edit].

2. Apply the determined edit to the track map.
3. Validate the post-press relationship matches the expected outcome.

## Verification
Confirm the track map reflects the correct edit (add/remove) based on the pre-press relationship.

## Constraints / Guardrails
- Only applies to direct relationships for track removal.
- Assumes the track exists in the pre-press state for direct relationships.
- Respects the rule that the same button and relationship always select the same edit.

## Output
Track map updated with the correct edit (add/remove) for the inspection pair based on its pre-press relationship.
