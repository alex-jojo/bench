---
name: state-prediction-r02-h15
description: |
  Button Press Effects Based on Inspection Pair Relationship (Delegates to Track Edit Logic)
---

# Button Press Effects Based on Inspection Pair Relationship

## Purpose
Apply track modifications based on the inspection pair's pre-press relationship (direct, indirect, disconnected) for specific buttons (K1, K2, K3).

## When to Use
When processing button presses (K1, K2, K3) that require track edits contingent on the connectivity state of their assigned inspection pair (AB, CD, BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: relationship evaluation needed | provides: relationship classification and track edit rule lookup]
2. For **K1 (AB):**  
   - If AB is **disconnected**, remove a track connected to E (e.g., CE).  
   - If AB is **indirect** (A-E-B), add AB.  
3. For **K2 (CD):**  
   - If CD is **direct**, remove CD.  
   - If CD is **disconnected**, add BC.  
4. For **K3 (BE):**  
   - If BE is **disconnected**, add BE.  
   - If BE is **direct**, remove a track connected to E (e.g., AE).  

## Verification
- Confirm the inspection pair's relationship was classified correctly via the reused logic.
- Validate the applied track edit matches the button-specific rule for the identified relationship.

## Constraints / Guardrails
- Edit targets depend on button-specific rules defined in this skill.
- Relationship evaluation must occur before the button press.
- Unresolved cases (e.g., K3 removing BE when direct) may require additional context beyond the inspection pair relationship.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules.
