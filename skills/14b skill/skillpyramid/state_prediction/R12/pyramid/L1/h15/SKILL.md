---
name: state-prediction-r12-h15
description: |
  Provisional Skill for Instance H15 with CD Track Toggle Reuse
---

# Provisional Skill for Instance H15

## Purpose
Predict track map changes for button presses (K1, K3) and delegate CD track toggling (K2) to a shared atomic operation.

## When to Use
For task instance H15, when processing button presses (K1, K2, K3) on a 5-station track map (A-E) with evolving connectivity states.

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, or K3)
- Pre-press relationship status of the inspection pair (direct, indirect, or disconnected)

## Workflow
1. **For K1 (AB):**  
   - If A and B are indirectly connected (no direct track but connected via other stations), add AB.  
   - If A and B are directly connected (AB exists), remove AB.  

2. **For K3 (BE):**  
   - If B and E are directly connected (BE exists), add AD.  
   - If B and E are indirectly connected (no BE but connected via other stations), remove CE.  

3. **For K2 (CD):**  
   - [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on pre-press relationship]

## Verification
- Confirm K1 toggles AB correctly based on direct/indirect states (as per steps 1-3 of trajectory H15).  
- Confirm K3 toggles AD/CE based on BE's pre-press state (as per steps 2-4 of trajectory H15).  
- Confirm K2 delegates CD track toggling to `toggle-cd-track` skill, which verifies CD track presence/absence based on pre-press relationship.

## Constraints / Guardrails
- K1 and K3 rules are specific to this instance and cannot be generalized.  
- K2 behavior is fully delegated to `toggle-cd-track` and follows its constraints.  
- Unresolved K3 edit logic (AD/CE selection) remains as per original analysis.

## Output
- Modified track map reflecting button-press-induced changes for K1, K2, and K3, with CD toggling handled by the shared `toggle-cd-track` skill.
