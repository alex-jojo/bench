---
name: attribute-driven-gift-packing-pattern
description: |
  High-level skill for attribute-based gift packing and sealing
---

# Attribute-Driven Gift Packing Pattern  

## Purpose  
Provides a standardized framework for selecting gift items based on order attributes and sealing boxes after exact item requirements are met.  

## When to Use  
For scenarios requiring item selection via attribute conditions (member, first_order, birthday, gift_wrap, courier) and strict sealing after one unit of each required item.  

## Inputs / Expected Context  
- Order attributes: `member`, `first_order`, `birthday`, `gift_wrap`, `courier`  
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Ribbon), `f` (Pad), `x` (Sticker), `y` (Coaster)  

## Workflow  
1. **Attribute Evaluation**: Check which attributes are true (e.g., `member: true`, `gift_wrap: true`).  
2. **Item Selection**: Pack items based on attribute combinations:  
   - `member` and `courier` → `a`, `b`, `d`, `f`, `x`  
   - `first_order` and `member` → `b`, `d`, `f`  
   - `birthday` and `gift_wrap` → `a`, `b`, `c`, `d`, `e`  
   - `first_order` → `a`, `b`, `d`  
   - `courier` → `d`, `f`  
   - `gift_wrap` → `e`, `x` (conditional on other attributes)  
3. **Sealing**: Call `seal()` only when the box contains exactly one unit of each required item (no duplicates, no extras).  

## Verification  
- Confirm box contains only required items (no unneeded additions like `y` or `c` when `birthday: false`).  
- Ensure sealing occurs only after all required items are packed once.  

## Constraints / Guardrails  
- No item removal once packed.  
- Sealing must occur exactly when all required items are present.  
- Unneeded items (e.g., `y` when `gift_wrap: false`) must not be included.  

## Output  
Sealed box with exactly one unit of each required item, based on the order attributes and packing rules.
