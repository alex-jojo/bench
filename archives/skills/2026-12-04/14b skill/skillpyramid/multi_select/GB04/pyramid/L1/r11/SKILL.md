---
name: multi-select-gb04-r11
description: |
  Gift-Packing Skill for Profile-22 with birthday-card delegation
---

# Gift-Packing Skill for Profile-22

## Purpose
Pack items for orders with `first_order: true`, `member: true`, `courier: true`, `gift_wrap: false`, and `birthday: false`, delegating birthday-card logic to a shared atomic skill.

## When to Use
This skill applies to orders matching the profile: `first_order: true`, `member: true`, `courier: true`, `gift_wrap: false`, and `birthday: false`.

## Inputs / Expected Context
- Order attributes: `first_order: true`, `member: true`, `courier: true`, `gift_wrap: false`, `birthday: false`
- Shelf inventory with items a (Tea), b (Cookies), d (Tasting sample) available
- Access to the shared skill `include-birthday-card-when-birthday-true`

## Workflow
1. [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: include item c if needed]
2. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.
3. Seal the box once all required items are included.

## Verification
- Confirm the gift box contains exactly one unit each of **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.
- Confirm **c (Birthday card)** is not included (as `birthday` is false in this profile's context).

## Constraints / Guardrails
- Only applicable for the specific profile with `birthday: false`
- Does not handle other item inclusion rules outside the defined profile
- Relies on the shared skill to manage `birthday`-dependent logic

## Output
- A gift box containing **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** with no **c (Birthday card)** (as `birthday` is false).
