---
name: multi-select-gb01-r03
description: |
  Gift Packing Skill (Profile-02)
---

```markdown
# Gift Packing Skill (Profile-02)

## Applicability Rules
- **a (Tea)**: Required if `member` is true (confirmed in R03).
- **b (Cookies)**: Required if `first_order` is false (confirmed in R03).
- **c (Birthday card)**: Never required when `birthday` is false (R03 excludes it).
- **d (Tasting sample)**: No clear rule; untested.
- **e (Decorative ribbon)**: Not required when `gift_wrap` is false (R03 includes it, but task failed).
- **f (Extra cushioning pad)**: Always required (confirmed in R03).
- **x (Brand sticker)**: Required if `member` is true (confirmed in R03).
- **y (Coaster)**: Required if `courier` is false (R03 includes it, but task failed).

## Packing & Sealing Procedure
1. Pack `a`, `b`, `f`, `x`, and `y` for all orders (confirmed in R03).
2. Pack `e` only if `gift_wrap` is true (R03's inclusion of `e` with `gift_wrap` false suggests this rule is untested).
3. Avoid `c` and `d` unless `birthday` is true (R03 excludes them when `birthday` is false).
4. Seal only after confirming the box contains exactly the required items (R03's failure indicates potential over-inclusion).

## Unresolved Uncertainty
- **e (Decorative ribbon)**: May or may not be required when `gift_wrap` is false. R03's inclusion led to a failed task, but this could reflect an error in the episode rather than a rule.
- **y (Coaster)**: May be required for pickup (`courier` false), but this is untested due to limited data.
- **d (Tasting sample)**: No observed inclusion or exclusion in R03; requires further analysis.
```
