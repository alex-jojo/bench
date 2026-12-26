---
name: multi-select-gb09-r09
description: |
  Gift-Packing Skill for Profile-16 (R09) with reusable cushioning logic
---

# Gift-Packing Skill for Profile-16 (R09)

## Purpose
Pack required items for gift boxes under Profile-16 conditions, delegating cushioning pad inclusion to a shared atomic skill.

## When to Use
When processing orders with `courier: true` and no birthday, gift wrap, or membership attributes.

## Inputs / Expected Context
- Order attributes: `courier` (true/false), `birthday` (false), `gift_wrap` (false), `member` (false), `first_order` (unknown)
- Shelf items: a (Tea), b (Cookies), e (Decorative ribbon)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** when `courier` is true.  
2. [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: adds item f if required]  
3. **Avoid** packing **e (Decorative ribbon)**.  
4. Seal the box only after all required items are added.  

## Verification
- Confirm **a**, **b**, and **f** (via reuse) are present when `courier: true`.  
- Ensure **e** is excluded.  
- Validate that the reused skill correctly applies based on `courier` status.

## Constraints / Guardrails
- This skill assumes `birthday: false`, `gift_wrap: false`, and no membership context.  
- Does not handle conditions involving `member`, `first_order`, or `gift_wrap`.  
- Relies on the `pack-extra-cushioning-pad-for-courier` skill for item f logic.

## Output
- A sealed box containing **a**, **b**, and **f** (if `courier: true`), with **e** excluded.
