---
name: state-prediction-r01-h12
description: |
  Provisional Skill: Button Press Effects and Track Toggling with Shared Operation
---

# Button Press Effects and Track Toggling with Shared Operation

## Purpose
Provide a provisional analysis of button press effects on track maps using the shared `toggle-inspection-pair-track` operation for consistent behavior across all buttons.

## When to Use
When analyzing button press effects on track maps for K1 (AB), K2 (CD), and K3 (BE), particularly when toggling direct tracks between assigned inspection pairs.

## Inputs / Expected Context
- The current state of the track map
- The button pressed (K1, K2, or K3)
- The inspection pair mapping (AB for K1, CD for K2, BE for K3)

## Workflow
1. For K1, [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair].
2. For K2, [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair].
3. For K3, [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair].
4. Document any observed discrepancies where the button's effect does not align with the inspection pair (e.g., K2 adding BC instead of toggling CD).

## Verification
- Confirm that K1, K2, and K3 correctly toggle their assigned inspection pair tracks using the shared operation.
- For K2, verify whether the CD track is toggled or if an unexpected track (e.g., BC) is modified, documenting any inconsistencies.

## Constraints / Guardrails
- The `toggle-inspection-pair-track` operation assumes accurate inspection pair mappings (AB for K1, CD for K2, BE for K3).
- K2’s behavior may deviate from expected toggling of CD, requiring further investigation.

## Output
A track map with all buttons’ assigned tracks toggled as per their inspection pairs, with any discrepancies documented for K2.
