---
name: state-prediction-r01-h05
description: |
  Skill for Track Toggle with Edge Case Handling
---

# Track Toggle with Edge Case Handling

## Purpose
Execute the [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair] for K1 (AB), K2 (CD), or K3 (BE), while noting observed inconsistencies.

## When to Use
When pressing K1, K2, or K3 to toggle their assigned inspection pair's direct track (AB, CD, or BE), but with awareness of potential unrelated track modifications.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair mapping (AB for K1, CD for K2, BE for K3)

## Workflow
1. Delegate to [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair] to toggle the direct track for the pressed button's inspection pair.
2. Note: Observed cases where unrelated tracks (e.g., DE, AE) were modified during button presses may indicate system inconsistencies or untested edge cases.

## Verification
- Confirm the direct track between the inspection pair's stations is toggled (added if absent, removed if present).
- Log any unexpected track modifications (e.g., DE, AE) as potential anomalies for further investigation.

## Constraints / Guardrails
- This skill assumes the toggle-inspection-pair-track operation works as intended for the assigned inspection pairs.
- Exceptions like unrelated track changes (e.g., Step 1: K3 removes DE; Step 4: K1 adds AE) should be flagged for validation.

## Output
The track map with the direct track between the inspection pair's stations toggled, along with any observed anomalies.
