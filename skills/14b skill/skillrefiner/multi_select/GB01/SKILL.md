---
name: gb01-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Item inclusion conditions
- **c (Birthday card)**: Required if `birthday=true` (GB01/R02, R04, R05, R17). Excluded if `birthday=false` (GB01/R09, R20).
- **e (Decorative ribbon)**: Required if `gift_wrap=true` (GB01/R07, R09, R10, R17). Excluded if `gift_wrap=false` (GB01/R03, R04).
- **f (Extra cushioning pad)**: Required if `courier=true` (GB01/R01, R02, R05, R20). Excluded if `courier=false` (GB01/R07, R09).
- **a (Tea) and b (Cookies)**: Required if `first_order=true` (GB01/R09, R11, R20). No evidence confirms exclusion under other conditions.
- **d (Tasting sample)**: Inclusion unresolved. Packed in some `first_order=true` cases (GB01/R11, R12) but absent in others (GB01/R09, R19). No confirmed attribute link.
- **x (Brand sticker) and y (Coaster)**: Excluded in all successful cases (GB01/R05, R11, R17). Inclusion in failed attempts (GB01/R03, R13) earned no reward, suggesting they are unneeded.

## Conflicts and unresolved cases
- **d (Tasting sample)**: Conflicting evidence prevents definitive rule. Packed in `first_order=true` and `gift_wrap=true` contexts (GB01/R11, R12) but absent in similar profiles (GB01/R09, R19). No attribute directly triggers its inclusion.
- **a (Tea) and b (Cookies)**: Required when `first_order=true` (GB01/R09, R11, R20), but no evidence confirms their exclusion under other conditions. May be default inclusions for first-time buyers.
- **x (Brand sticker)**: Excluded in all successful cases despite `member=true` in some (GB01/R03, R13). No rule links membership to its inclusion.

## Actions
- Pack items matching required conditions (c, e, f, a, b) based on order attributes.
- Exclude x and y unless explicit rules apply (none confirmed).
- Avoid packing d unless `first_order=true` and `gift_wrap=true` (unresolved, but supported by GB01/R11, R12).
- Seal only when all required items are present and no unneeded items are included.