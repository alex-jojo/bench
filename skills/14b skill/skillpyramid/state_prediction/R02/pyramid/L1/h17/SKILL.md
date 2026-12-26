---
name: state-prediction-r02-h17
description: |
  Provisional skill for instance with reused track edit logic
---

# Provisional Skill for Instance  

## Purpose  
Execute button-specific track modifications using the shared `track-edit-based-on-relationship` skill for inspection pairs AB, CD, and BE.  

## When to Use  
When processing button presses (K1, K2, or K3) for trajectory H17, requiring track edits based on pre-press relationships of their assigned inspection pairs.  

## Inputs / Expected Context  
- Current track map state  
- Button press (K1, K2, or K3)  
- Inspection pair relationship (direct/indirect/disconnected) for the button’s assigned pair  

## Workflow  
1. **Button K1 (AB):**  
   - [reuse skill: track-edit-based-on-relationship | when: K1 pressed | provides: modify tracks based on AB relationship]  
2. **Button K2 (CD):**  
   - [reuse skill: track-edit-based-on-relationship | when: K2 pressed | provides: modify tracks based on CD relationship]  
3. **Button K3 (BE):**  
   - [reuse skill: track-edit-based-on-relationship | when: K3 pressed | provides: modify tracks based on BE relationship]  

## Verification  
- Confirm relationship evaluation (direct/indirect/disconnected) aligns with graph traversal of the current track map.  
- Validate edits match observed rules:  
  - K3: Disconnected → add BE; Direct → remove AE.  
  - K1: Indirect → add AB; Direct → add CD (tentative).  
  - K2: Disconnected → add BC (tentative).  
- Note: K1’s disconnected behavior and K1/K2’s rules for other relationships remain untested.  

## Constraints / Guardrails  
- Rules for K1 (disconnected) and K1/K2 (direct/indirect) are unconfirmed and may require further validation.  
- Edits depend on button-specific rules defined in higher-level skills.  

## Output  
A track map modified according to the inspection pair’s pre-press relationship and button-specific rules, with unresolved cases flagged for review.
