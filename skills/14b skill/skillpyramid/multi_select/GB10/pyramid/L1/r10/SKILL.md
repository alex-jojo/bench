---
name: multi-select-gb10-r10
description: |
  Provisional Gift-Packing Skill (Instance R10) using conditional item inclusion
---

# Provisional Gift-Packing Skill (Instance R10)

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes, delegating to a shared policy for item selection.

## When to Use
When processing an order with known attributes (birthday, courier, gift_wrap, first_order) and needing to pack a gift box with specific items.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. **Determine required items**:  
   [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of items to include]  
2. **Pack required items**:  
   Use `pack("<item>")` for each item returned by the conditional-item-inclusion skill.  
3. **Seal the box**: Call `seal()` when all required items are packed (no extra items).  

## Verification
- Confirm that the box contains exactly one unit of each item required by the conditional-item-inclusion skill's output for the current order attributes.  
- Ensure no unneeded items are present in the box.  

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion skill.  
- Follow the shared policy's constraints to avoid assuming additional requirements beyond tested conditions.  

## Output
A sealed gift box containing only the items explicitly required by the conditional-item-inclusion skill based on the current order's attributes.
