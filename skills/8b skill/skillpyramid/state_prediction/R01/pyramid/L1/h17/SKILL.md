---
name: state-prediction-r01-h17
description: |
  Skill: Track Toggle and Connectivity Classification with reuse of track-toggle-classification
---

# Track Toggle and Connectivity Classification

## Purpose
Classifies the relationship between stations in an inspection pair before toggling their track using a reusable classification skill.

## When to Use
- When assessing the state of a track before a button press.
- When determining the effect of a button press on connectivity.

## Inputs / Expected Context
- The current map state (track presence/absence).
- The inspection pair assigned to the button (e.g., "AB", "CD", "BE").

## Workflow
1. [reuse skill: track-toggle-classification | when: assessing track state | provides: classification and toggle]
2. Use the classification result from the reused skill to determine the relationship state.

## Verification
- Confirm the classification aligns with the map state before the toggle.
- Validate the toggle action aligns with the track's presence/absence change.

## Constraints / Guardrails
- Only affects the track specified in the inspection pair.
- Assumes the same button and relationship always select the same edit.
- Does not account for indirect paths unless explicitly tracked.

## Output
- The classification of the inspection pair (direct, indirect, disconnected) before the toggle.
- The updated track state after the toggle.
