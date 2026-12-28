---
name: multi-select-gb11-r07
description: |
  Skill: Gift Packing for Courier Delivery
---

```markdown
### Skill: Gift Packing for Courier Delivery
**Applicability:**
- **f (Extra cushioning pad)**: Required when `courier` is true (as seen in R07, where courier was true and f was included).
- **a (Tea)**: Uncertain; no attribute directly links to its inclusion in R07.
- **b (Cookies)**: Uncertain; no attribute directly links to its inclusion in R07.
- **c (Birthday card)**: Excluded (birthday is false in R07).
- **d (Tasting sample)**: Excluded (no attribute links to its inclusion in R07).
- **e (Decorative ribbon)**: Excluded (gift_wrap is false in R07).
- **x (Brand sticker)**: Excluded (no attribute links to its inclusion in R07).
- **y (Coaster)**: Excluded (no attribute links to its inclusion in R07).

**Packing and Sealing Procedure:**
1. **Pack** `f` if `courier` is true (confirmed in R07).
2. **Pack** `a` and `b` if no conflicting attributes (untested in R07).
3. **Seal** only when the box contains exactly one unit of each required item (as per R07, sealed after packing a, b, f).

**Unresolved Uncertainties:**
- `a`, `b`, and other items (c, d, e, x, y) may depend on untested attributes (e.g., `first_order`, `member`) not observed in R07.
- The inclusion of `a` and `b` could be unrelated to the order attributes, requiring further evidence.

**Evidence Cited:**
- R07: `courier` = true → `f` included; `gift_wrap` = false → `e` excluded; `birthday` = false → `c` excluded.
- No other trajectories provided to confirm or refute rules for `a`, `b`, or other items.
```
