---
name: multi-select-gb01-r17
description: |
  Skill: Gift Packing for Birthday and Gift Wrap Orders
---

```markdown
### Skill: Gift Packing for Birthday and Gift Wrap Orders

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **a (Tea), b (Cookies):** Unresolved; included in this profile but not determined by the given attributes. Could be required by `gift_wrap` and `birthday` (two attributes), but evidence is insufficient to confirm.

**Packing and Sealing Procedure:**
1. **Pack items** based on the following rules:
   - If `birthday` is true, pack `c`.
   - If `gift_wrap` is true, pack `e` and `f`.
   - If `gift_wrap` and `birthday` are both true, pack `a` and `b` (unconfirmed).
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **a (Tea) and b (Cookies):** Their inclusion is not ruled out by evidence but is not confirmed by the attributes `birthday`, `gift_wrap`, or others. They may be required by a combination of two attributes (e.g., `gift_wrap` and `birthday`), but this remains untested with the current data.
- **x (Brand sticker), y (Coaster):** Not included in this profile, but their conditions are not determined by the given attributes.

**Citation:**
- Trajectory R17 (profile-25) confirms `c`, `e`, `f` are required under `birthday` and `gift_wrap`. Items `a` and `b` are included but lack attribute-based justification. No evidence rules out their inclusion based on other combinations.
```
