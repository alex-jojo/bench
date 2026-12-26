---
name: multi-select-gb01-r17
description: |
  Gift-Packing Skill for Store Profile with Conditional Inclusion
---

# Gift-Packing Skill for Store Profile

## Purpose
Pack gift boxes with items based on order attributes and observed patterns, delegating conditional inclusion of `c`, `e`, and `f` to a shared atomic skill.

## When to Use
Used when processing gift orders with attributes `birthday`, `gift_wrap`, or `courier` set to true, and when observed patterns suggest inclusion of untested items like `a` and `b`.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Shelf inventory for items `a`, `b`, `c`, `e`, `f`
- Access to the `conditional-item-inclusion` skill

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes `birthday`, `gift_wrap`, or `courier` are true | provides: conditional inclusion of items `c`, `e`, and `f`]
2. Pack items `a` (Tea) and `b` (Cookies) **only** if `gift_wrap` is true, based on observed patterns (e.g., R17).  
3. Seal the box with `seal()` **only** when the box contains:  
   - Items included via `conditional-item-inclusion` (c, e, f as per attributes),  
   - Items `a` and `b` if `gift_wrap` is true.  
4. **Do not** add duplicate items or unneeded items (e.g., `d`, `x`, `y`).  

## Verification
- Confirm items `c`, `e`, and `f` are included per `conditional-item-inclusion` rules.  
- Confirm items `a` and `b` are included **only** if `gift_wrap` is true (based on observed patterns).  
- Ensure no extraneous items (`d`, `x`, `y`) or duplicates are added.  

## Constraints / Guardrails
- The shared `conditional-item-inclusion` skill governs only items `c`, `e`, and `f`.  
- Items `a` and `b` are packed based on untested patterns and must be validated separately.  
- No constraints are established for `d`, `x`, or `y` in this trajectory.  

## Output
A gift box containing:  
- Exactly one unit of `c`, `e`, or `f` (as per `birthday`, `gift_wrap`, or `courier` attributes),  
- Items `a` and `b` **only** if `gift_wrap` is true (per observed patterns),  
- No duplicates or unrelated items.
