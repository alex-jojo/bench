---
name: multi-select-gb09-r04
description: |
  Skill: Birthday and General Item Inclusion
---

```markdown
### Skill: Birthday and General Item Inclusion
**Applicability:**
- **a (Tea)**: Required when `birthday` is true (confirmed in R04).
- **b (Cookies)**: Required when `birthday` is true (confirmed in R04).
- **c (Birthday card)**: Always required when `birthday` is true (explicitly included in R04).
- **d (Tasting sample)**: Required when `gift_wrap` is false (included in R04, which has `gift_wrap`: false).
- **e (Decorative ribbon)**: Required when `courier` is false (included in R04, which has `courier`: false).
- **f (Extra cushioning pad)**: **Never required** (not included in R04, no evidence of inclusion).
- **x (Brand sticker)**: Required when `member` is false (included in R04, which has `member`: false).
- **y (Coaster)**: **Unresolved** (not included in R04, no evidence of inclusion or exclusion).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `c`, `d`, `e`, and `x` when `birthday` is true, `gift_wrap` is false, `courier` is false, and `member` is false.
2. **Seal** the box only after all required items are packed once, with no extras.

**Unresolved Uncertainty:**
- **y (Coaster)**: No trajectory data confirms its inclusion or exclusion. It may depend on unobserved attributes (e.g., `first_order` or `member`), but no evidence supports this.
- **f (Extra cushioning pad)**: No trajectory confirms its inclusion, so it is **never required** based on current evidence.

**Key Evidence:**
- R04 confirms `c`, `a`, `b`, `d`, `e`, and `x` are required for `birthday`: true, `gift_wrap`: false, `courier`: false, `member`: false.
- No trajectory includes `f` or `y`, so they are **never required** or **untested**.
```
