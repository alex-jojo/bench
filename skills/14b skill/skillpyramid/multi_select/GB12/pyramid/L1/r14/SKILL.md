---
name: multi-select-gb12-r14
description: |
  Provisional Skill for Gift Box Packing (Delegated to Attribute-Based Inclusion)
---

# Provisional Skill for Gift Box Packing (Delegated)

## Purpose
Delegate gift box packing to the shared attribute-based inclusion and sealing validation logic, ensuring compliance with R14-specific conditions.

## When to Use
When handling orders with `first_order` true, `gift_wrap` true, and `birthday` true, where items a (Tea), b (Cookies), d (Tasting sample), and e (Decorative ribbon) are required.

## Inputs / Expected Context
- Order attributes: `first_order` true, `gift_wrap` true, `birthday` true
- Shelf items with known inclusion rules (a, b, d, e)
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes match R14 conditions | provides: item inclusion and sealing validation]
2. Confirm the shared skill handles:
   - Inclusion of `a`, `b`, `d`, `e` based on `first_order` and `gift_wrap`
   - Exclusion of `c`, `f`, `x`, `y` due to R14-specific overrides
3. Seal the box only after validation by the shared skill

## Verification
- Shared skill ensures exactly one unit of required items (a, b, d, e) with no extras
- R14-specific overrides prevent inclusion of `c`, `f`, `x`, `y`

## Constraints / Guardrails
- R14-specific overrides take precedence over general rules
- Sealing must only occur after shared skill validation

## Output
A sealed box containing exactly one unit of `a`, `b`, `d`, `e` with no unneeded items.
