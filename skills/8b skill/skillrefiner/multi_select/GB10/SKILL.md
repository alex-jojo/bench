---
name: gb10-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence. All conditions are derived from observed patterns in historical episodes.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **Item a (Tea)**: Always required. Pack regardless of other attributes.
- **Item b (Cookies)**: Always required. Pack regardless of other attributes.
- **Item c (Birthday card)**: Required if birthday is true. Exclude otherwise.
- **Item d (Tasting sample)**: Required if gift_wrap is false. Exclude otherwise.
- **Item e (Decorative ribbon)**: Required if gift_wrap is true. Exclude if gift_wrap is false.
- **Item f (Extra cushioning pad)**: Required if gift_wrap is true or courier is true. Exclude otherwise.
- **Item x (Brand sticker)**: Excluded if gift_wrap is true. No evidence supports inclusion under other conditions.
- **Item y (Coaster)**: Excluded if gift_wrap is true. No evidence supports inclusion under other conditions.

## Key Observations
- **GB10/R03**: Confirms a, b, c, and f are included when gift_wrap is true and birthday is true, aligning with rules for a, b, c, and f.
- **GB10/R13**: Validates e is included when gift_wrap is true, supporting its inclusion condition.
- **GB10/R05**: Demonstrates d is included when gift_wrap is false, confirming its condition.
- **GB10/R12**: Shows a and b are always included, resolving conflicting claims about first_order dependencies.
- **GB10/R07**: Confirms x and y are excluded when gift_wrap is true, aligning with exclusion rules.

