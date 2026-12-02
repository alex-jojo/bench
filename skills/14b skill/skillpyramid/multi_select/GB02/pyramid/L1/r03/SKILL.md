---
name: multi-select-gb02-r03
description: |
  Provisional Skill for Gift Packing with Decorative Ribbon and Cushioning Pad Reuse
---

# Provisional Skill for Gift Packing with Decorative Ribbon and Cushioning Pad Reuse

## Purpose
Pack gift items based on order attributes, reusing atomic rules for decorative ribbon and cushioning pad.

## When to Use
- When processing gift orders with potential for birthday, gift wrapping, or courier delivery

## Inputs / Expected Context
- Current order slip with attributes (birthday, gift_wrap, courier)
- Access to shelf items (a-f, x-y)
- Existing packing rules for non-shared items

## Workflow
1. Pack `c` (Birthday card) if `birthday` is true  
2. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap is true | provides: pack e]  
   *Note: This handles decorative ribbon (e) when gift_wrap is true*  
3. Pack `d` (Tasting sample) if gift_wrap is true (uncertain requirement)  
4. Pack `a` (Tea) and `b` (Cookies) only if explicitly required by order (uncertain)  
5. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: courier is true | provides: pack f]  
   *Note: This handles cushioning pad (f) when courier is true*  
6. Seal the box when all required items are included  

## Verification
- Confirm `c` is present when `birthday` is true  
- Confirm `d`, `a`, and `b` are included per explicit order requirements  
- Ensure no extraneous items are included  
- Validate sealing occurs only when all required items are packed  

## Constraints / Guardrails
- Reuse references handle e (gift_wrap) and f (courier) exclusively  
- Uncertain items (d, a, b) require explicit confirmation  
- Must not override other packing rules or attributes  
- Task failure may indicate missing items from uncertain categories  

## Output
- Correctly packed gift box with:  
  - `c` if birthday  
  - `e` if gift_wrap  
  - `f` if courier  
  - Possibly `d`, `a`, and/or `b` based on uncertain requirements  
- Sealed box when all required items are included
