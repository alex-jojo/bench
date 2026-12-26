---
name: multi-select-gb01-r14
description: |
  Gift-Packing Skill for Profile-09 with delegated core rules
---

# Gift-Packing Skill for Profile-09

## Purpose
Apply profile-specific packing logic while reusing core rules for birthday, gift-wrap, and courier attributes.

## When to Use
Used for gift-packing tasks matching Profile-09's observed patterns, including:
- Orders with `birthday` attribute
- Orders requiring `gift_wrap`
- Courier delivery scenarios

## Inputs / Expected Context
- Order slip with `birthday`, `gift_wrap`, and `courier` attributes
- Shelf access to items a, c, e
- Delegation to [reuse skill: core-packing-rules | when: attribute checks | provides: standard inclusion rules]

## Workflow
1. [reuse skill: core-packing-rules | when: attribute checks | provides: standard inclusion rules]
2. Avoid adding **a (Tea)** unless additional constraints are confirmed (unresolved).
3. Seal the box only when all required items are included and no extras.

## Verification
- Confirm core rules executed correctly (c, e, f added per attributes)
- Verify **a (Tea)** is excluded unless validated by additional constraints
- Ensure box contains exactly one unit of each required item

## Constraints / Guardrails
- **a (Tea)** remains context-dependent and unverified
- Core rules handle only items c, e, f
- Must be used with explicit profile-specific validation steps
- Final seal requires complete validation of all items

## Output
Gift box containing:
- Birthday card (c) if `birthday` is true
- Decorative ribbon (e) if `gift_wrap` is true
- Extra cushioning (f) if `courier` is true
- No unverified items (like a) unless explicitly confirmed
