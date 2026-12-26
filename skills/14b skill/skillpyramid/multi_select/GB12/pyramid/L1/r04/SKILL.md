---
name: multi-select-gb12-r04
description: |
  Provisional Gift-Packing Skill with attribute-based inclusion delegation
---

# Provisional Gift-Packing Skill

## Purpose
Delegate attribute-driven item inclusion and sealing validation to lower-level atomic skill, focusing on profile-specific requirements for birthday gifts.

## When to Use
When packing birthday gifts where `birthday` is true, requiring tea, cookies, and birthday card, while excluding decorative ribbon (e) when `gift_wrap` is false.

## Inputs / Expected Context
- Order attributes with `birthday` explicitly true
- Shelf items with known inclusion rules
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: birthday is true | provides: item inclusion validation]
2. Pack items determined by attribute checks (a, b, c required by birthday attribute)
3. Ensure no unneeded items (like e when gift_wrap is false) are included
4. Seal box only after validation confirms exact required items with no extras

## Verification
- Confirm delegation to atomic skill correctly includes a, b, c when birthday is true
- Validate exclusion of e when gift_wrap is false via atomic skill checks
- Ensure seal() is called only after atomic validation confirms compliance

## Constraints / Guardrails
- Only operates when `birthday` is explicitly true
- Relies on atomic skill's exclusion rules for e when gift_wrap is false
- Must not include items not validated by the delegated skill

## Output
A sealed box containing exactly tea (a), cookies (b), and birthday card (c) with no extras, validated by attribute-based inclusion checks.
