---
name: pack-decorative-ribbon-and-cushioning-pad
description: |
  Pack decorative ribbon (e) when gift_wrap is true and cushioning pad (f) when courier is true
---

# Decorative Ribbon and Cushioning Pad Packing

## Purpose
Pack decorative ribbon (e) and extra cushioning pad (f) based on gift_wrap and courier attributes respectively.

## When to Use
- When gift_wrap is true (requires decorative ribbon e)
- When courier is true (requires cushioning pad f)

## Inputs / Expected Context
- Current order slip with gift_wrap and courier attributes
- Access to shelf items e (decorative ribbon) and f (cushioning pad)

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes are present | provides: conditional packing of e and f]
2. If gift_wrap is true, pack one unit of e (decorative ribbon)
3. If courier is true, pack one unit of f (extra cushioning pad)
4. Do not pack any other items

## Verification
- Confirm that e is present in the box when gift_wrap is true
- Confirm that f is present in the box when courier is true
- Ensure no other items are included

## Constraints / Guardrails
- Only applies to items e and f
- Does not handle other packing rules or attributes
- Must be used as a component of broader packing policies

## Output
- Exactly one unit of e if gift_wrap is true
- Exactly one unit of f if courier is true
- No other items in the box
