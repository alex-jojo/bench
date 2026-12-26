---
name: state-prediction-r12-h10
description: |
  Skill: Button Action Rules from Trajectory H10 (with CD toggle reuse)
---

# Button Action Rules from Trajectory H10

## Purpose
Execute button-specific track modifications based on pre-press station relationships, delegating CD toggling to a shared operation.

## When to Use
When executing button actions (K1, K2, K3) in the context of trajectory H10's observed track modification patterns.

## Inputs / Expected Context
- Current track map state
- Pre-press relationship status of inspection pairs (AB for K1, CD for K2, BE for K3)

## Workflow
1. **For K2 (CD):**  
   [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on C-D relationship]

2. **For K3 (BE):**  
   - If B-E relationship is "disconnected": Pressing K3 adds BD.  
   - If B-E relationship is "indirect": Pressing K3 removes BD.  
   - *Evidence:*  
     - Step 3: B-E disconnected → BD added.  
     - Step 4: B-E indirectly connected → BD removed.

3. **For K1 (AB):**  
   - If A-B relationship is "disconnected": Pressing K1 adds AE.  
   - *Evidence:* Step 1: A-B disconnected → AE added.

## Verification
- Confirm K2 toggles CD track correctly via reuse reference.  
- Validate K3 modifies BD based on B-E relationship state.  
- Verify K1 adds AE when A-B are disconnected.

## Constraints / Guardrails
- K1 behavior is undefined for "direct" or "indirect" A-B relationships.  
- K3's BD selection logic remains unexplained but follows observed patterns.  
- Only applies to trajectory H10's specific button-relationship mappings.

## Output
- Modified track map reflecting button-press actions per H10's rules.
