---
name: multi-select-gb06-r13
description: |
  Skill: Gift Packing for First Order with Gift Wrap
---

```markdown
### Skill: Gift Packing for First Order with Gift Wrap

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **d (Tasting sample):** Required when `first_order` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **c (Birthday card):** Not required (birthday is false).
- **f (Extra cushioning pad):** Not required (no evidence in this profile).
- **x (Brand sticker):** Not required (no evidence in this profile).
- **y (Coaster):** Not required (no evidence in this profile).

**Packing and Sealing Procedure:**
1. **Pack `a`** if `first_order` is true.
2. **Pack `b`** if `first_order` is true.
3. **Pack `d`** if `first_order` is true.
4. **Pack `e`** if `gift_wrap` is true.
5. **Seal** when the box contains exactly one unit of each required item (`a`, `b`, `d`, `e`) and no others.

**Unresolved Uncertainty:**
- The inclusion of `a` (Tea) may also depend on `member` being true, but this profile only confirms `first_order` as the trigger. No evidence rules out `member` as a potential factor in this case.
- The policy may require additional items (e.g., `f`, `x`, `y`) under different attribute combinations, but this profile does not include them.

**Cited Evidence:**
- **R13 (Step 1-4):** Packed `a`, `e`, `b`, `d` when `gift_wrap` and `first_order` were true. Sealed successfully. No evidence supports `c`, `f`, `x`, or `y` in this profile.
```
