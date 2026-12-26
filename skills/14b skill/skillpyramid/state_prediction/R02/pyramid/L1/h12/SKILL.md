---
name: state-prediction-r02-h12
description: |
  Skill for pressing K1 (AB) to add direct track AB when A and B are indirectly connected, using shared relationship-based edit logic.
---

# Press K1 (AB) to Add Direct Track When Indirectly Connected

## Purpose
Trigger track modification for K1 (AB) based on the pre-press relationship between A and B, delegating to shared relationship evaluation logic.

## When to Use
- Button pressed: K1 (AB)
- Inspection pair (AB) is indirectly connected (e.g., via E and C)

## Inputs / Expected Context
- Current track map state
- Button press: K1 (AB)
- Inspection pair: AB

## Workflow
[reuse skill: track-edit-based-on-relationship | when: K1 pressed and AB indirectly connected | provides: apply relationship-based track edit]
- The shared skill evaluates if AB is indirectly connected (e.g., via E and C)
- Applies predefined rule: Add direct track AB when indirectly connected

## Verification
- Confirm AB was indirectly connected before press (e.g., via E and C)
- Verify direct track AB was added
- Ensure no other tracks were modified

## Constraints / Guardrails
- Rule applies only to K1 when AB is indirectly connected
- Based on single observed example (Step 3 trajectory), may require additional validation
- Does not handle cases where multiple valid edits exist for the same relationship

## Output
Track map with direct AB added if pre-press relationship was indirect
