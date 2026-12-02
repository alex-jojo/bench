---
name: multi-select-gb02-r04
description: |
  Gift Box Packing Rules Based on Order Attributes with Shared Tea/Cookies
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Packs gift box items based on order attributes, reusing a shared operation for unconditional Tea and Cookies inclusion.

## When to Use
- When gift wrapping, first_order, birthday, or courier status is true/false
- As a base requirement for all gift boxes with conditional additions

## Inputs / Expected Context
- Order attributes: `member`, `first_order`, `gift_wrap`, `birthday`, `courier`
- No specific input required for shared operations

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: unconditional base items | provides: a, b]
2. If `gift_wrap` is true, pack **e** (Decorative ribbon)
3. If `first_order` is true, pack **d** (Tasting sample)
4. Seal the box only after including all required items (no extras, no omissions)

## Verification
- Confirm box contains exactly one unit of "a" (Tea), "b" (Cookies), and conditionally "e" or "d"
- No other items should be present from this skill's execution

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit
- Shared operation handles base items; conditional logic handles additions

## Output
- Box with "a" (Tea), "b" (Cookies), and conditionally "e" or "d" based on order attributes
