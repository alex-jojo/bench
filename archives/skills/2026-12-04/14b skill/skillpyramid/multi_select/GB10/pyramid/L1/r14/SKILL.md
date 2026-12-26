---
name: multi-select-gb10-r14
description: |
  Gift-Packing Skill for Profile-14 with shared conditional packing
---

# Gift-Packing Skill for Profile-14

## Purpose
Pack items based on observed conditions for Profile-14, delegating birthday card and cushioning pad logic to a shared atomic skill.

## When to Use
- When handling Profile-14 gift orders with known attributes: `first_order: true`, `member: true`, `gift_wrap: true`, `birthday: false`, `courier: false`

## Inputs / Expected Context
- Order attributes: `first_order` (true), `member` (true), `gift_wrap` (true), `birthday` (false), `courier` (false)
- Shelf items: `a` (Tea), `b` (Cookies), `d` (Tasting sample), `e` (Decorative ribbon)

## Workflow
1. [reuse skill: pack-birthday-card-and-cushioning | when: birthday or courier attributes | provides: conditional packing of c and f]
2. Pack `b` (Cookies), `d` (Tasting sample), `e` (Decorative ribbon), and `a` (Tea) based on observed inclusion in R14 trajectory
3. Seal the box after all required items are added

## Verification
- Confirm presence of `b`, `d`, `e`, and `a` in box
- Ensure `c` and `f` are excluded (as `birthday` and `courier` are false)
- Validate no extraneous items are packed

## Constraints / Guardrails
- Only applies to Profile-14 with confirmed attributes
- Relies on shared skill for conditional packing of `c` and `f`
- Does not handle alternative attribute combinations

## Output
- Items `a`, `b`, `d`, `e` in box
- No `c` or `f` (due to false `birthday`/`courier` attributes)
- Box sealed with exactly required items
