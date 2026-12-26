---
name: multi-select-gb01-r17
description: |
  Gift Packing Skill for Profile-25 with core rules delegated
---

# Gift Packing Skill for Profile-25

## Purpose
Pack gift box with profile-specific items while delegating core attribute-based inclusions to shared rules

## When to Use
Used for gift-packing workflows with Profile-25 attributes when:
- Order slip includes birthday, gift_wrap, and courier attributes
- Profile-specific rules for additional items apply

## Inputs / Expected Context
- Order slip with `birthday`, `gift_wrap`, and `courier` attributes
- Access to shelf items a, b, c, e, f
- Delegation to [reuse skill: core-packing-rules | when: attribute checks | provides: core item inclusions]

## Workflow
1. [reuse skill: core-packing-rules | when: attribute checks | provides: core item inclusions]
2. Pack **a (Tea)** and **b (Cookies)** if `gift_wrap=true` (observed in this case, but not definitively confirmed as a rule)  
3. Seal the box after all required items are packed  

## Verification
- Confirm core rules correctly added c, e, f based on attributes via [reuse skill: core-packing-rules | when: attribute checks | provides: core item inclusions]
- Verify presence of **a** and **b** when `gift_wrap=true` (profile-specific check)
- Ensure no extra copies of any item are added

## Constraints / Guardrails
- Only handles items a, b in addition to core rule items
- Delegates attribute-based inclusions to core-packing-rules
- No evidence rules out other attributes (e.g., `member`, `first_order`) affecting inclusion
- No data confirms whether extra copies of any item are invalid or required

## Output
Gift box containing:
- Core items c, e, f (when applicable) via [reuse skill: core-packing-rules | when: attribute checks | provides: core item inclusions]
- Profile-specific items a and b (when `gift_wrap=true`)
