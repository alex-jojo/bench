---
name: state-prediction-r11-h14
description: |
  Use track-toggle-inspection-pair to handle button effects with known limitations
---

# Button Effects with Inspection Pair Toggle

## Purpose
Execute track toggles for inspection pairs (AB, CD, BE) using a shared atomic operation, while acknowledging known anomalies in button behavior.

## When to Use
When pressing buttons K1, K2, or K3 to toggle tracks between their assigned inspection pairs (AB, CD, BE), but with awareness of inconsistent behavior in some cases.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair mapping: K1=AB, K2=CD, K3=BE

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track between inspection pair]
2. Confirm the button's assigned inspection pair (AB, CD, or BE) using the inspection_pairs mapping.
3. Execute the toggle operation through the shared skill, which handles presence/absence logic.

## Verification
Check if the track between the inspection pair's stations has been flipped (added/removed) as expected by the shared skill.

## Constraints / Guardrails
- K1 may inconsistently affect CD instead of AB (observed in Step 6)
- K3 shows no clear pattern for BE toggling (Steps 2/5 affect AE/CE instead)
- These anomalies suggest potential data errors or untested edge cases

## Output
Track state between inspection pair stations is toggled (via shared skill), with anomalies noted in constraints.
