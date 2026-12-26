---
name: state-prediction-r12-h03
description: |
  Provisional Skill for Trajectory H03 with CD Toggle Delegation
---

# Provisional Skill for Trajectory H03

## Purpose
Provisional implementation for state prediction in trajectory H03 with validated CD track toggling via shared operation

## When to Use
When executing state prediction tasks for trajectory H03 with incomplete rule validation, specifically when K2 button actions require CD track toggling

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, K3)
- Inspection pair relationships (direct/indirect/disconnected)

## Workflow
1. **K2 (CD):**  
   [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on pre-press relationship]

2. **K1 (AB):**  
   - When AB is disconnected, pressing K1 adds AE (non-pair track)  
   - *Unresolved: Target selection logic not determined by inspection pair*

3. **K3 (BE):**  
   - When BE is disconnected, pressing K3 adds BD (non-pair track)  
   - *Unresolved: Target selection logic not determined by inspection pair*

## Verification
- Confirm K2 behavior matches toggle-cd-track verification criteria (CD track removal when direct, addition when disconnected/indirect)
- Validate K1/K3 anomaly patterns through additional test cases

## Constraints / Guardrails
- K1/K3 behavior remains unverified and potentially inconsistent
- Only K2 has validated deterministic behavior through shared operation
- CD track toggling is strictly governed by toggle-cd-track rules

## Output
- Updated track map with CD track toggled as per K2 rules
- Partial state prediction results with unresolved K1/K3 behavior
