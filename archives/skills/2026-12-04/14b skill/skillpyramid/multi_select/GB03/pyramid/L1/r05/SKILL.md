---
name: multi-select-gb03-r05
description: |
  Profile-13 Gift-Packing Skill with Delegated Conditional Inclusions
---

# Profile-13 Gift-Packing Skill

## Purpose
Handle item inclusion for Profile-13 by delegating birthday/gift-wrap logic to shared skill, then applying profile-specific rules for tasting samples and standard items.

## When to Use
When processing gift boxes for Profile-13 with verified conditional rules and standard item inclusions.

## Inputs / Expected Context
- Order attributes: `first_order` (boolean), `member` (boolean), `courier` (boolean)
- Shelf availability of items `d` (Tasting sample), `a` (Tea), `b` (Cookies)
- Delegated handling of `birthday` and `gift_wrap` via shared skill

## Workflow
1. [reuse skill: conditional-inclusion-birthday-ribbon | when: birthday: true or gift_wrap: true | provides: conditional inclusion of c and e]
2. If `first_order` is true, pack one unit of `d` (Tasting sample)
3. Pack one unit each of `a` (Tea) and `b` (Cookies) regardless of attributes
4. Seal the box when all required items are included

## Verification
- Confirm `d` is present when `first_order` is true
- Confirm `a` and `b` are always included
- Verify shared skill's output includes `c` (if `birthday` is true) and/or `e` (if `gift_wrap` is true)
- Ensure no items beyond `c`, `d`, `e`, `a`, and `b` are included

## Constraints / Guardrails
- Relies on shared skill for `c` and `e` inclusion logic
- Does not validate shelf availability of `d`, `a`, or `b`
- `first_order` is the only explicitly tested attribute for `d`

## Output
Box containing:
- `d` (if `first_order` is true)
- `a` and `b` (always)
- `c` (if `birthday` is true)
- `e` (if `gift_wrap` is true)
