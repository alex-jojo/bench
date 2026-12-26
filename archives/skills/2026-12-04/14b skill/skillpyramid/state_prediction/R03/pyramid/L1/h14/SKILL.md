---
name: state-prediction-r03-h14
description: |
  Provisional Skill for Instance using state-dependent track toggle
---

### Provisional Skill for Instance

**Supported Rules:**
- **K1 (AB)**: Delegates to [reuse skill: button-toggle-state-dependent-track | when: AB relationship state | provides: track toggle based on pre-press relationship]
- **K2 (CD)**: Delegates to [reuse skill: button-toggle-state-dependent-track | when: CD relationship state | provides: track toggle based on pre-press relationship]
- **K3 (BE)**: Delegates to [reuse skill: button-toggle-state-dependent-track | when: BE relationship state | provides: track toggle based on pre-press relationship]

**Unresolved Cases:**
- No evidence confirms consistency of toggle patterns across different states for K1 and K3 (e.g., K1's AD removal in H14 step 1 may be an isolated case not tied to AB's status).
- K2's AE addition in H14 step 4 requires validation against other CD relationship states.

**Applicability:**
- These rules apply only to the observed trajectory (H14) and depend on the shared mechanism for state-dependent track toggling.

**Evidence:**
- H14, step 1: K1 removes AD when AB is direct.
- H14, step 2: K3 removes BE when BE is direct.
- H14, step 3: K3 removes BC when BE is disconnected.
- H14, step 4: K2 adds AE when CD is direct.

## Workflow
1. Identify the button press (K1, K2, K3) and its assigned inspection pair (AB, CD, BE).
2. Determine the pre-press relationship classification (direct/indirect/disconnected) for the inspection pair.
3. [reuse skill: button-toggle-state-dependent-track | when: relationship state | provides: track toggle based on pre-press relationship]
4. Confirm the toggle action aligns with the shared mechanism's rules for the identified relationship state.

## Verification
- Validate that the toggle action matches the shared skill's expected behavior for the pre-press relationship state.
- Ensure the modified track is connected to the inspection pair's stations as per the shared skill's constraints.

## Constraints / Guardrails
- Relies on the shared skill's state-dependent logic for track selection.
- Cannot resolve edge cases where multiple tracks could be toggled (e.g., K3 toggling BC/DE when BE is disconnected).
