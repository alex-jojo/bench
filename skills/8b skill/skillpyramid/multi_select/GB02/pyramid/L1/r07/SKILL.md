---
name: multi-select-gb02-r07
description: |
  Gift Packing Skill (Provisional) with shared tea/cookies packing
---

# Gift Packing Skill (Provisional)

## Purpose
Packages gift items based on order attributes while reusing the shared tea/cookies packing operation.

## When to Use
- When gift wrapping, first_order, birthday, or courier status is true/false
- As a base requirement for all gift boxes with conditional additions

## Inputs / Expected Context
- No specific input required; this skill operates independently of order attributes

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: tea and cookies]
2. Pack **e** (Decorative ribbon) if `gift_wrap` is true
3. Seal the box only after confirming the box contains exactly the required items (no extras, no omissions)

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from the shared skill
- Confirm **e** (Decorative ribbon) is present when `gift_wrap` is true
- No other items should be present from this skill's execution

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit

## Output
- Box with exactly one unit of "a" (Tea) and "b" (Cookies) from the shared skill
- Additional items based on conditional rules
