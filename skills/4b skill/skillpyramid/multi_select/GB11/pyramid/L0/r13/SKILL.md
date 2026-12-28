---
name: multi-select-gb11-r13
description: |
  Skill: Gift Packing for First Order with Courier Delivery
---

```markdown
### Skill: Gift Packing for First Order with Courier Delivery

**Applicability:**
- **a (Tea)**: Required for `first_order` (true).
- **b (Cookies)**: Required for `first_order` (true).
- **d (Tasting sample)**: Required for `courier` (true).
- **f (Extra cushioning pad)**: Required for `courier` (true).
- **c (Birthday card)**: Not required (`birthday` is false).
- **e (Decorative ribbon)**: Not required (`gift_wrap` is false).
- **x (Brand sticker)**: Unresolved; no attribute explicitly rules it out.
- **y (Coaster)**: Unresolved; no attribute explicitly rules it out.

**Packing and Sealing Procedure:**
1. **Pack** `a`, `b`, `d`, and `f` based on `first_order` and `courier` attributes.
2. **Do not pack** `c`, `e`, `x`, or `y` unless explicitly required by other attributes (e.g., `gift_wrap` or `member`).
3. **Seal** only when the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **y (Coaster)**: Not ruled out by the given attributes. Its inclusion may depend on untested factors (e.g., `member` or `gift_wrap`), but the evidence does not confirm its necessity in this profile.
- **x (Brand sticker)**: Similarly unresolved; no attribute in this order profile (`birthday: false`, `member: false`, `first_order: true`, `gift_wrap: false`, `courier: true`) explicitly requires it.

**Key Evidence:**
- In the recorded attempt (R13), `e` (ribbon) was packed but not rewarded (0 points), indicating it is unneeded for this profile.
- The sealed box contained `a`, `b`, `d`, `e`, `f`, but the task failed, suggesting the correct box should exclude `e` and possibly include `y` (though `y` was not packed).
- `c` (birthday card) was not packed, aligning with `birthday: false`.

**Untested Possibility:**
- `y` (Coaster) might be required for `courier` delivery in some profiles, but this is not confirmed by the evidence.

**Evidence Rules Out:**
- `e` (Ribbon) is not required for `gift_wrap: false`.
- `c` (Birthday card) is not required for `birthday: false`.
```
