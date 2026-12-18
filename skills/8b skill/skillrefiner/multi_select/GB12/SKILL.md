---
name: gb12-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence to determine inclusion conditions for each item.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Item conditions

- **Item c (Birthday card)**: Required if `birthday=true` (supported by GB12/R06, GB12/R17, GB12/R15). Conflicting evidence in GB12/R11 may indicate an error or untested exception.
- **Item e (Decorative ribbon)**: Required if `gift_wrap=true` (confirmed by GB12/R02, GB12/R06, GB12/R12, GB12/R13, GB12/R17). Excluded when `gift_wrap=false` (GB12/R04).
- **Item f (Extra cushioning pad)**: Required if `courier=true` (confirmed by GB12/R08, GB12/R10, GB12/R15, GB12/R18). No conflicting evidence.
- **Items a (Tea), b (Cookies), d (Tasting sample)**: Required if `first_order=true` and `member=true` (confirmed by GB12/R05, GB12/R08, GB12/R14, GB12/R15). Gift_wrap status does not override this condition.
- **Items x (Brand sticker), y (Coaster)**: Untested and excluded in all observed cases. No confirmed rules for inclusion.

## Key observations
- `birthday → c` (GB12/R06, GB12/R17, GB12/R15) but contradicted in GB12/R11.
- `gift_wrap → e` (GB12/R02, GB12/R06, GB12/R12, GB12/R13, GB12/R17) but excluded when `gift_wrap=false` (GB12/R04).
- `courier → f` (GB12/R08, GB12/R10, GB12/R15, GB12/R18) with no contradictions.
- `first_order + member → a, b, d` (GB12/R05, GB12/R08, GB12/R14, GB12/R15) despite gift_wrap variations.
- `x` and `y` show no consistent inclusion patterns across traces.

## Conflicts and unresolved cases
- **c (Birthday card)**: Conflicting evidence in GB12/R11 may indicate an error or untested exception.
- **a, b, d**: Overlap with gift_wrap conditions in GB12/R14, but primary rule remains `first_order + member`.
- **x, y**: No confirmed inclusion rules; excluded in all observed cases.

