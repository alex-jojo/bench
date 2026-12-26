---
name: state-prediction-r12-h12
description: |
  **Skill:** Predict track edits for K1, K2, K3 buttons with relationship-based rules, reusing CD toggle logic for K2
---

# State Prediction for Track Edits (H12)

## Purpose
Predict track modifications based on button presses and pre-press relationship status, with specialized logic for K2 delegating to a shared CD toggle operation.

## When to Use
When analyzing button presses (K1, K2, K3) in a track map state with known pre-press relationships between inspection pairs.

## Inputs / Expected Context
- Current track map state
- Pre-press relationship status for inspection pairs (AB, CD, BE)

## Workflow
- **K1 (AB):**  
  - *Disconnection:* Add a track connecting A to another station (e.g., AE).  
  - *Indirect connection:* Add a direct track between A and B.  
  **Evidence:** Trajectory H12 steps 2 (disconnected → added AE) and 6 (indirect → added AB).

- **K2 (CD):**  
  [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on pre-press relationship]

- **K3 (BE):**  
  - *Disconnection:* Add a track connecting B to another station (e.g., BD).  
  - *Indirect connection:* Remove a track (e.g., BD) that is part of the indirect path between B and E.  
  **Evidence:** Trajectory H12 steps 4 (disconnected → added BD) and 5 (indirect → removed BD).  

## Verification
- For K1: Confirm AE added when AB disconnected, AB added when indirect.
- For K2: Confirm CD track is removed when directly present, added when absent/indirect (via toggle-cd-track).
- For K3: Confirm BD added when BE disconnected, BD removed when indirect.

## Constraints / Guardrails
- K1 and K3 logic remains task-specific; K2 delegates to shared CD toggle logic.
- Only applies to button presses in the given inspection pair context.
- Unresolved cases: K2's indirect action (removing AC) observed once but not tested further.

## Output
- Predicted track map modifications for each button press based on pre-press relationships.
