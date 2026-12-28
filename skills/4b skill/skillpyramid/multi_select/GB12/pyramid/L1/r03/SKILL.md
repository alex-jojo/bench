---
name: multi-select-gb12-r03
description: |
  When to use multi-select-gb12-r03.
---

# Gift Box Packing Skill (Instance: R03)

## Applicability
- **a (Tea)**: Required when `first_order` is true (applies to this profile).
- **b (Cookies)**: Required when `first_order` is true (applies to this profile).
- **c (Birthday card)**: Never required (birthday is false).
- **d (Tasting sample)**: Required when `courier` is true (applies to this profile).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (but is false here, so untested).
- **f (Extra cushioning pad)**: Required when `courier` is true (applies to this profile).
- **x (Brand sticker)**: Never required (member is false).
- **y (Coaster)**: Untested (no profile attribute directly links to it).

## Packing Procedure
[reuse skill: attribute-based-item-selection-and-sealing | when: first_order=true and courier=true | provides: attribute-driven item selection and sealing]

## Sealing Procedure
- Seal only after all required items are packed once. The sealed box must contain exactly one unit of each required item.

## Unresolved Uncertainty
- **e (Decorative ribbon)**: Its inclusion is untested in this profile (gift_wrap is false, but it was packed). Evidence from this trajectory does not confirm or rule it out definitively.
- **y (Coaster)**: No profile attribute directly links to it, and no evidence in this trajectory confirms its inclusion.

## Key Evidence
- **R03**: The sealed box contained `e`, `b`, `f`, `a`, `d` but failed, indicating that the correct box must include additional items (e.g., `c` or `x`), though no evidence confirms this.
- **Policy**: Items are required based on at most two attributes. `f` and `d` are confirmed by `courier`, `a` and `b` by `first_order`. `e` is untested.

## Verification
- Confirm box contains exactly one unit of each required item.
- Ensure no extra items are packed beyond required ones.

## Constraints / Guardrails
- Items are required based on at most two attributes.
- Sealing is only allowed when the box meets the exact item count criteria.
- No item can be removed once packed.

## Output
A sealed box containing exactly one unit of each required item, determined by the order attributes.
