

```markdown
# Gift Packing Skill for Order Attributes

## Application Procedure
1. **Determine required items** based on the current order attributes.
2. **Pack** each required item once (even if already present).
3. **Seal** the box only when it contains exactly one unit of each required item and no other items.

## Conditional Rules
- **a (Tea):** Required if `member` and `first_order` are true, or `courier` is true, or `gift_wrap` and `birthday` are true, or `first_order` is true, or `member` and `courier` are true.
- **b (Cookies):** Required if `member` and `first_order` are true, or `courier` is true, or `gift_wrap` is true, or `first_order` is true, or `member` and `courier` are true.
- **c (Birthday card):** Required if `birthday` is true and `gift_wrap` is true, or `birthday` is true.
- **d (Tasting sample):** Required if `courier` is true, or `gift_wrap` is true, or `first_order` is true, or `member` and `courier` are true.
- **e (Decorative ribbon):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **x (Brand sticker):** Required if `member` is true.
- **y (Coaster):** Unresolved; not required in most cases.

## Unresolved Uncertainty
- **y (Coaster):** No evidence confirms its inclusion in this profile. It may be required in other scenarios not tested here.
- **e (Decorative ribbon):** Required if `gift_wrap` is true, but may be required in other scenarios not tested here.

## Evidence Cited
- Multiple sources confirm that items are required based on the attributes listed above. However, some items like y are not required in most cases and remain unresolved.
```