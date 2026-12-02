---
name: multi-select-gb12-r02
description: |
  Skill: Gift Packing Policy for Profile-14
---

```markdown
### Skill: Gift Packing Policy for Profile-14

**Applicability:**
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **a (Tea), b (Cookies), d (Tasting sample):** Required based on `first_order` and `member` being true. (Unconfirmed; evidence is limited to this single case.)
- **c (Birthday card):** Never required when `birthday` is false.
- **f (Extra cushioning pad), x (Brand sticker), y (Coaster):** Not required in this profile. (No evidence for inclusion in this case.)

**Packing and Sealing Procedure:**
1. **Pack items** based on the order attributes:
   - If `gift_wrap` is true, include `e`.
   - If `first_order` and `member` are true, include `a`, `b`, and `d`.
   - Exclude `c` if `birthday` is false.
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `a`, `b`, and `d` may depend on additional attributes not explicitly tied to this profile. No further evidence confirms their conditions beyond this single trajectory.
- The absence of `f`, `x`, and `y` in the successful box does not rule out their inclusion in other profiles; they may be required under different attribute combinations.

**Cited Evidence:**
- **R02 (Step 5):** Sealed box contains `d`, `a`, `b`, `e` (successful task).  
- **R02 (Step 4):** `e` was packed when `gift_wrap` was true.  
- **R02 (Step 3):** `a`, `b`, and `d` were packed in a first-order, member profile.
```
