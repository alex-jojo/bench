---
name: multi-select-gb12-r10
description: |
  Gift-Packing Skill for Profile-17 with Birthday Card Reuse
---

# Gift-Packing Skill for Profile-17

## Purpose  
Pack gift box according to profile-specific rules, delegating birthday card inclusion to a shared operation.

## When to Use  
When processing orders for Profile-17, particularly when "Birthday occasion" may be marked Yes.

## Inputs / Expected Context  
- Order slip with `birthday`, `gift_wrap`, and `courier` attributes  
- Shelf availability of items a (Tea), b (Cookies), c (Birthday card), f (Extra cushioning pad)  
- Prior packing steps for other items (a, b, f)

## Workflow  
1. [reuse skill: check-birthday-include-c | when: birthday is true | provides: adds Birthday card to box]  
2. Pack `a`, `b`, and `f` as observed in R10, but verify against other attributes (e.g., `courier`, `gift_wrap`) in future cases.  
3. Seal only when all required items are included (no over/under-packing).  

## Verification  
- Confirm item `c` is present **only when** `birthday` is true (via reuse verification)  
- Ensure `a`, `b`, and `f` are packed according to observed patterns  
- Validate no extra items are included beyond required ones

## Constraints / Guardrails  
- Birthday card handling is strictly delegated to `check-birthday-include-c`  
- Does not handle other items or attributes (e.g., `gift_wrap`, `courier`)  
- Must not be used in isolation to determine full packing rules  

## Output  
- A gift box containing:  
  - `c` (Birthday card) if `birthday: true`  
  - `a`, `b`, and `f` as per observed patterns  
  - No extraneous items  

## Applicability Rules  
- **Item `c` (Birthday card)**: Handled by `check-birthday-include-c` skill  
- **Items `a` (Tea), `b` (Cookies), `f` (Extra cushioning pad)**: Possibly required under unspecified conditions (no conflicting evidence in this record)  
- **Other items**: No evidence for `d`, `e`, `x`, or `y` in this record  

## Unresolved Cases  
- No evidence for `d`, `e`, `x`, or `y` in this record  
- No comparison to other trajectories to confirm rules for `a`, `b`, or `f`  
- `a`, `b`, and `f` might be required only when `courier` is true (as in R10), but this remains untested
