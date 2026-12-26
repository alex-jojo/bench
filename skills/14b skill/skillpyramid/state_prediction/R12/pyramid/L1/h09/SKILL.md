---
name: state-prediction-r12-h09
description: |
  Provisional Skill for Button Actions with CD Track Toggle Reuse
---

# Button Action Rules with CD Track Toggle Delegation

## Purpose
Execute button press actions for stations A-E with specialized logic for K1, K3, and CD track toggling via shared atomic operation.

## When to Use
When processing button presses (K1, K2, K3) in a state prediction task with a 5-station network (A-E) and track connectivity rules.

## Inputs / Expected Context
- Current track map state
- Pre-press relationship status for inspection pairs (AB, CD, BE)
- Button press action (K1, K2, or K3)

## Workflow
1. **For K1 (AB)**
   - If C and D are disconnected: Add AE track (confirmed by H09 step 1)
   - If C and D are indirect: Add AB track (observed in H09 step 6, untested)

2. **For K2 (CD)**
   [reuse skill: toggle-cd-track | when: K2 pressed | provides: toggle CD track based on connectivity]

3. **For K3 (BE)**
   - If C and D are disconnected: Add BD track (H09 step 2)
   - If C and D are indirect: Remove BD track (H09 step 4)

## Verification
- Confirm AE/AB/BD track modifications match pre-press relationship states
- Validate CD track toggling through toggle-cd-track skill outputs
- Ensure all changes align with H09 trajectory observations

## Constraints / Guardrails
- K1's indirect → AB rule requires further validation
- Only applies to 5-station network with specified inspection pairs
- CD track toggling is strictly handled by toggle-cd-track skill

## Output
- Modified track map reflecting button press action outcomes
- Consistent with H09 trajectory rules and toggle-cd-track implementation
