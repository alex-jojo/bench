---
name: track-relationship-classification
description: |
  Classifies station pairs using the track-relationship-classifier skill to determine direct, indirect, or disconnected states
---

# Track Relationship Classification

## Purpose
Evaluates the connectivity state (direct, indirect, disconnected) of a station pair using the track-relationship-classifier skill.

## When to Use
- Before pressing a button to determine the relationship of its assigned pair
- When analyzing station connectivity in the current map state

## Inputs / Expected Context
- Current track configuration (presence/absence of tracks)
- Inspection_pairs mapping (button → station pair)
- Map topology (station connections via tracks)

## Workflow
[reuse skill: track-relationship-classifier | when: station pair evaluation | provides: direct/indirect/disconnected classification]
1. Pass current track state, inspection_pairs, and map topology to the classifier
2. Receive classification result (direct, indirect, or disconnected)
3. Return the classification as the evaluation outcome

## Verification
- Confirm classifier output matches expected classifications (direct for existing tracks, indirect for connected paths, disconnected for no routes)
- Validate against known cases (e.g., K1: AB becomes direct when track is present)

## Constraints / Guardrails
- Only evaluates current map state before any button presses
- Relies on classifier's connectivity algorithm for indirect path detection
- Does not account for button effects or future state changes

## Output
- **direct**: Track exists between assigned pair
- **indirect**: No direct track but stations are connected via other tracks
- **disconnected**: No direct or indirect path exists
