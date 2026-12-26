---
name: state-prediction-r08-h03
description: |
  Provisional Skill for Button Press Effects using shared toggle logic
---

# Provisional Skill for Button Press Effects

## Purpose
Determine button press effects by delegating track toggling to the shared inspection pair logic, while documenting observed anomalies

## When to Use
When analyzing button press outcomes for tracks AB, CD, or BE, particularly when verifying consistency with inspection pair mappings

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair mapping (AB, CD, or BE)
- Pre-press connectivity status of the pair

## Workflow
1. [reuse skill: button-toggle-inspection-pair-track | when: button press occurs | provides: track toggle based on connectivity]
2. Document observed discrepancies where button behavior deviates from expected inspection pair effects

## Verification
- Confirm track toggle matches shared skill's output (add/remove based on pre-press state)
- Note anomalies where actual edits differ from inspection pair (e.g., K2 modifying BC/DE instead of CD)

## Constraints / Guardrails
- Anomalies like K2's inconsistent behavior are documented but do not override the shared toggle logic
- This skill preserves specific trajectory observations while reusing the core operational pattern

## Output
- Track state after button press (toggled or unchanged)
- Documentation of any observed inconsistencies with inspection pair mappings
