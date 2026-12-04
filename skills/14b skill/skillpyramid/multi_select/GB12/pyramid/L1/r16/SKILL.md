---
name: multi-select-gb12-r16
description: |
  Provisional Gift-Packing Skill with Delegated Birthday Logic
---

# Provisional Gift-Packing Skill

## Purpose  
Pack gift box items based on order attributes, with externalized handling for birthday-related inclusions via reuse reference.

## When to Use  
When processing gift box packing tasks with unspecified or partially validated item requirements.

## Inputs / Expected Context  
- Order slip with attributes: `birthday`, `first_order`, `courier`, `gift_wrap`  
- Shelf access to items `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)  

## Workflow  
1. [reuse skill: check-birthday-include-c | when: birthday=true | provides: adds "Birthday card" to box]  
2. For `courier` deliveries, tentatively include item `f` (Extra cushioning pad)  
3. Pack items `a` (Tea) and `d` (Tasting sample) if `first_order` is true (unvalidated assumption)  
4. Seal the box only after all conditional items are processed  

## Verification  
- Confirm item `c` is present when `birthday`=true via the delegated check  
- Validate `f` inclusion aligns with `courier` status  
- Ensure no extraneous items are added beyond conditional rules  

## Constraints / Guardrails  
- Birthday card inclusion is externally managed via `check-birthday-include-c`  
- Courier padding (`f`) and first-order items (`a`/`d`) remain unvalidated assumptions  
- Must not assume `gift_wrap` affects item selection unless explicitly confirmed  

## Output  
- A gift box containing:  
  - "Birthday card" (item `c`) if `birthday`=true (via external check)  
  - "Extra cushioning pad" (item `f`) if `courier`=true  
  - "Tea" (item `a`) and "Tasting sample" (item `d`) if `first_order`=true  
- Task success depends on alignment with hidden validation rules
