---
name: multi-select-gb06-r06
description: |
  When to use multi-select-gb06-r06.
---

### Skill: Gift Packing for Birthday with Gift Wrap

**Applicability:**
- **a (Tea):** Always required for first_order (true) and gift_wrap (true).
- **b (Cookies):** Always required for first_order (true) and gift_wrap (true).
- **c (Birthday card):** Unresolved; not included in successful box despite birthday (true). May be required only when gift_wrap is false.
- **d (Tasting sample):** Required for first_order (true) and gift_wrap (true).
- **e (Decorative ribbon):** Always required for gift_wrap (true).
- **f (Extra cushioning pad):** Always required for gift_wrap (true).
- **x (Brand sticker):** Never required (not included in successful box).
- **y (Coaster):** Never required (not included in successful box).

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: first_order is true and gift_wrap is true | provides: packing based on order attributes]
2. **Seal** when the box contains exactly the items packed by the reused skill (no extras, no missing required items).

**Unresolved Uncertainty:**
- **c (Birthday card):** Not included in the successful box despite birthday (true). May be required only when gift_wrap is false, but this is not confirmed by the single trajectory. Alternative explanations include conditional requirements based on other attributes (e.g., member status, courier delivery) not explicitly tested here.
- **x and y:** Not included in any successful box, but no evidence rules them out entirely. They may be optional or dependent on unobserved attributes.

## Purpose
Delegates attribute-driven packing to a shared skill when conditions are met.

## When to Use
- When `first_order` is true
- When `gift_wrap` is true
- When `birthday` is true (in conjunction with gift_wrap)
- When `courier` or `member` conditions are relevant (as per the shared skill)

## Inputs / Expected Context
- `first_order` (boolean)
- `courier` (boolean)
- `gift_wrap` (boolean)
- `birthday` (boolean)
- `member` (boolean)

## Workflow
1. [reuse skill: attribute-driven-packing | when: first_order is true and gift_wrap is true | provides: packing based on order attributes]
2. Ensure exactly one unit of each required item and no extras.

## Verification
- Box contains exactly one unit of each required item based on the shared skill's logic
- No extra items are packed
- All required items are included when their conditions are met

## Constraints / Guardrails
- Items are only packed when their respective conditions are true (as determined by the shared skill)
- No items are removed once packed
- Packing order is unrestricted
- Sealing is only allowed when the box contains exactly the required items

## Output
Expected result: A sealed box containing exactly one unit of each required item based on the order attributes and the shared skill's logic
