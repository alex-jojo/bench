---
name: multi-select-gb02-r03
description: |
  Gift Box Packing Rules with Conditional Additions
---

# Gift Box Packing Rules

## Purpose
Packages gift boxes according to order attributes, including conditional items while reusing base requirements.

## When to Use
- When gift wrapping, first_order, birthday, or courier status is true/false
- As a base requirement for all gift boxes
[reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: Tea (a) and Cookies (b)]

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday
- `gift_wrap` (boolean): Indicates if gift wrapping is requested
- `first_order` (boolean): Indicates if the customer is placing their first order
- `courier` (boolean): Indicates if delivery is required

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: Tea (a) and Cookies (b)]
2. Pack **c** (Birthday card) if `birthday: true`  
3. Pack **e** (Decorative ribbon) if `gift_wrap: true`  
4. Pack **d** (Tasting sample) if `gift_wrap: true`  
5. Seal only when the box contains exactly the required items (no extras)

## Verification
- Confirm box contains exactly one unit of "a" (Tea), "b" (Cookies), and conditionally added items
- No other items should be present from this skill's execution

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit

## Output
- Box with base items "a" (Tea) and "b" (Cookies) from the reused skill, plus conditionally added items
