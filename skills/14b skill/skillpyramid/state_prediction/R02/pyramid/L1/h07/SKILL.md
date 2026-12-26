---
name: state-prediction-r02-h07
description: |
  Apply button-specific track edits using shared relationship-based modification logic
---

# Provisional Skill for Instance H07

## Purpose
Execute button-press actions (K1, K3) by delegating track modification logic to a shared skill, using H07-specific rules for edit decisions.

## When to Use
When processing button presses for K1 (AB inspection pair) or K3 (BE inspection pair) that require modifying tracks based on pre-press connectivity states.

## Inputs / Expected Context
- Current track map state
- Pressed button (K1 or K3)
- Inspection pair (AB for K1, BE for K3)
- Button-specific rules:
  - **K1 (AB):** Add AB if indirect, uncertain behavior if direct
  - **K3 (BE):** Add BE if disconnected, remove BE if direct

## Workflow
1. Identify the pressed button (K1 or K3) and its assigned inspection pair (AB or BE).
2. [reuse skill: track-edit-based-on-relationship | when: relationship evaluation needed | provides: track edit based on button/relationship rules]

## Verification
- Confirm button and inspection pair identification matches input context
- Validate shared skill applied edit per H07's rules (AB added for indirect K1, BE removed for direct K3)
- Verify track map reflects expected modification from rule application

## Constraints / Guardrails
- **K1** when **A-B** is **direct** may have untested behavior (e.g., Step 4 of H07)
- **K3** behavior is deterministic based on B-E relationship state
- Button-specific rules must be explicitly defined in H07's context for proper shared skill execution

## Output
Track map modified according to H07's button-specific rules, with changes applied via shared relationship-based edit logic
