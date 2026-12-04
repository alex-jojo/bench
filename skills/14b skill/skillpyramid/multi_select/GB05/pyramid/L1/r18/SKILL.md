---
name: multi-select-gb05-r18
description: |
  Provisional Skill for Gift Box Packing (Instance R18) with conditional item inclusion
---

# Provisional Skill for Gift Box Packing (Instance R18)

## Purpose
Delegate standard gift item inclusion to conditional logic while preserving profile-specific handling of uncertain items

## When to Use
During gift box packing for R18 when evaluating order attributes for standard item inclusion and handling uncertain items

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: inclusion rules for c/e/f]

## Workflow
1. **Delegate standard item inclusion** via [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: inclusion rules for c/e/f]
2. **Avoid untested items** like `b` (Cookies) unless confirmed by additional evidence
3. **Seal** the box only when it contains exactly one unit of all required items and no extras

## Verification
- Confirm that items `c`, `e`, and `f` are handled via the conditional-gift-item-inclusion skill
- Confirm that item `b` remains under review for inclusion rules
- Confirm that sealing only occurs with complete required items

## Constraints / Guardrails
- This skill delegates standard items (c, e, f) to conditional-gift-item-inclusion
- Retains uncertainty around item `b` (Cookies) not covered by the shared skill
- Must be combined with other skills for complete packing logic

## Output
A gift box containing standard items per conditional rules and any profile-specific items under review
