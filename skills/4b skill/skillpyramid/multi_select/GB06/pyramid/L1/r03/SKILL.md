---
name: multi-select-gb06-r03
description: |
  When to use multi-select-gb06-r03.
---

### Skill: Gift Box Packing Policy for Profile-23

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `member` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `courier` is true.
- **e (Decorative ribbon):** Required when `courier` is true.
- **f (Extra cushioning pad):** Never required.
- **x (Brand sticker):** Required when `member` is true.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. [reuse skill: attribute-driven-packing | when: first_order is true, courier is true, gift_wrap is true, birthday is true, member is true | provides: packing items based on attributes]
2. **Seal** the box only when it contains exactly one unit of every required item and no others.

**Unresolved Uncertainty:**
- The inclusion of **e (Decorative ribbon)** when `courier` is true is not confirmed by other trajectories. It may depend on additional factors not captured in this profile. 
- The absence of **c (Birthday card)** in the sealed box (R03) suggests that `birthday` being true **does** require it, but this is based on a single failed attempt. Other profiles may vary.

**Evidence Cited:**
- **R03:** The sealed box lacked **c (Birthday card)**, leading to `task_success: false`, implying it should have been included when `birthday` is true.
- **R03:** **x (Brand sticker)**, **b (Cookies)**, and **d (Tasting sample)** were packed, aligning with `member`, `courier`, and `first_order` conditions.
