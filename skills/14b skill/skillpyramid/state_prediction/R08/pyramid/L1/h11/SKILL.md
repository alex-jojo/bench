---
name: state-prediction-r08-h11
description: |
  Provisional Skill using button-toggle-inspection-pair-track for track toggling
---

# Provisional Skill

## Purpose
Provisional skill for button press effects on track maps, delegating toggle logic to [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: track toggle based on connectivity]

## When to Use
When analyzing button press outcomes on track maps with inspection pairs AB (K1), CD (K2), or BE (K3)

## Inputs / Expected Context
- Current track map state
- Pressed button (K1, K2, or K3)
- Inspection pair mapping (K1: AB, K2: CD, K3: BE)

## Workflow
1. [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: track toggle based on connectivity]
2. Document observed outcomes, noting anomalies where track modifications deviate from expected inspection pair toggling

## Verification
- Confirm toggle behavior matches [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: track toggle based on connectivity] output
- Note inconsistencies like step 2 (K3 removing AD instead of BE) and step 3 (K1 adding CE instead of AB)

## Constraints / Guardrails
- Anomalies (e.g., K2 adding AC instead of CD) are unresolved but do not invalidate the core toggle logic
- This skill assumes button presses follow inspection pair mappings unless explicitly noted otherwise

## Output
- Track map with inspection pair track toggled (added/removed) based on pre-press connectivity
- Documentation of observed outcomes and anomalies
