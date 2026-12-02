---
name: state-prediction-r01-h12
description: |
  Determines the effect of pressing a button on track connectivity by leveraging track classification.
---

# State Prediction - Button Press Effect

## Purpose
Determines the effect of pressing a button on track connectivity by leveraging track classification.

## When to Use
- When assessing the state of a track before a button press.
- When determining the resulting connectivity after a toggle.

## Inputs / Expected Context
- The current map state (track presence/absence).
- The inspection pair assigned to the button (e.g., "AB", "CD", "BE").

## Workflow
1. [reuse skill: track-toggle-classification | when: assessing track state | provides: relationship classification]
2. Toggle the track: 
   - If classification is **disconnected**, add the direct track.
   - If classification is **direct**, remove the direct track.
   - If classification is **indirect**, leave the track unchanged (no direct toggle).

## Verification
- Confirm the track's presence/absence matches the toggle action.
- Validate the classification aligns with the map state before the press.

## Constraints / Guardrails
- Assumes the same button and relationship always select the same edit.
- Does not account for indirect paths unless explicitly tracked.
- Only affects the track specified in the inspection pair.

## Output
- The updated track state after the toggle.
- The classification result before the toggle.
