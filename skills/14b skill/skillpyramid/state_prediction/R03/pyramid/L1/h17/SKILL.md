---
name: state-prediction-r03-h17
description: |
  Skill: Button Press Effects and Track Connectivity (with shared toggle logic)
---

# Button Press Effects and Track Connectivity

## Purpose
Analyze button press effects on track connectivity, leveraging the shared state-dependent toggle mechanism for consistent track modifications.

## When to Use
When analyzing button press outcomes (K1, K2, K3) in trajectory H17, particularly when investigating inconsistencies between expected and observed track modifications.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks)
- Pre-press relationship classification (direct/indirect/disconnected) for the inspection pair
- Observed trajectory data (H17: steps 1-5)

## Workflow
1. Identify the button press (K1, K2, K3) and its assigned inspection pair (AB, CD, BE).
2. Determine the pre-press relationship between the pair's stations using connectivity analysis.
3. [reuse skill: button-toggle-state-dependent-track | when: button press occurs | provides: state-dependent track toggle]
4. Record the resulting track modification (addition/removal) and validate against the inspection pair's relationship classification.
5. Investigate discrepancies between expected and actual outcomes (e.g., K3's DE addition in step 2).

## Verification
- Confirm the shared toggle skill correctly identifies the track to modify based on the pre-press relationship.
- Validate that the observed outcome (e.g., DE addition in step 2) aligns with the shared skill's logic or identifies an exception.
- Ensure the cited trajectory (H17) is fully analyzed with the new toggle mechanism.

## Constraints / Guardrails
- K3's step 2 behavior (adding DE instead of BE) remains an unresolved edge case requiring further validation.
- The shared toggle skill may not account for all possible track configurations (e.g., multiple valid toggles when BE is disconnected).
- Original trajectory analysis must be preserved for historical reference.

## Output
Analysis of button press effects on track connectivity, including validation of the shared toggle mechanism and identification of unresolved discrepancies.
