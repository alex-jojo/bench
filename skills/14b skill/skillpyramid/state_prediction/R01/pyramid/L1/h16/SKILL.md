---
name: state-prediction-r01-h16
description: |
  Provisional Skill for Button Actions with Reused Track Toggle
---

# Provisional Skill for Button Actions

## Purpose
Provide provisional analysis of button press effects on track maps, delegating direct track toggling to a reusable atomic operation.

## When to Use
When analyzing button press outcomes in trajectory H16, particularly when the goal is to determine the effect of pressing K1, K2, or K3 on the inspection pair's direct track.

## Inputs / Expected Context
- The current state of the track map
- The button pressed (K1, K2, or K3)
- The inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. Identify the inspection pair assigned to the pressed button.
2. [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]
3. Document the resulting track map state after the toggle operation.
4. Note any additional track changes not covered by the toggle operation (e.g., K1 adding AE instead of AB in disconnected states).

## Verification
- Confirm that the direct track between the inspection pair's stations is toggled (added if absent, removed if present).
- Verify that no other tracks are modified unless explicitly documented as edge cases.

## Constraints / Guardrails
- This skill assumes the inspection pair mapping is accurate (AB for K1, CD for K2, BE for K3).
- The reuse reference only handles direct track toggling; additional behaviors (e.g., K1 adding AE instead of AB) are not covered by the shared operation and must be documented separately.
- Edge cases where buttons add tracks outside their inspection pair (e.g., K1 adding AE) are not explained by the core toggle mechanism and require further investigation.

## Output
A record of the track map state after the button press, including any direct track toggles and documented edge case modifications.
