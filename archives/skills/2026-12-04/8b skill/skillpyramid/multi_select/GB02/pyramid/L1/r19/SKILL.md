---
name: multi-select-gb02-r19
description: |
  Gift Box Packing Rules with Tea and Cookies as base requirement
---

# Gift Box Packing Rules

## Purpose
Packs gift boxes according to order attributes, leveraging a shared base requirement for Tea and Cookies.

## When to Use
- When gift wrapping, first_order, birthday, or courier status is true/false
- As a base requirement for all gift boxes with conditional additions

## Inputs / Expected Context
- No specific input required; this skill operates independently of order attributes

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: any | provides: tea and cookies]
2. Conditionally pack:
   - Add `c` (Birthday card) if `birthday` is true
   - Add `e` (Decorative ribbon) if `gift_wrap` is true
3. Never pack: `f`, `d`, `x`, `y`
4. Seal only when the box contains exactly the required items (no extras, no omissions)

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from the shared skill
- Validate conditional items are present when required
- Ensure no unneeded items are included

## Constraints / Guardrails
- This skill must be used after the base tea/cookies skill
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit

## Output
- Box with base Tea and Cookies, plus conditionally added items
