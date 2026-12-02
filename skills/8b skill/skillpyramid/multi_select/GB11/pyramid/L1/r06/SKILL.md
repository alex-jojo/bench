---
name: multi-select-gb11-r06
description: |
  Skill: Gift Box Packing Rules for Profile-02 with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules for Profile-02 with Conditional Item Inclusion

#### Applicability Rules
- **Item a (Tea):** Required if `member` is true (via conditional logic).
- **Item b (Cookies):** Required if `first_order` is false (via conditional logic).
- **Item d (Tasting sample):** Required if `courier` is false (via conditional logic).
- **Item e (Decorative ribbon):** Avoid when `gift_wrap` is false (via conditional logic).
- **Item c (Birthday card):** Never required (not included in this profile).
- **Item f (Extra cushioning pad):** Never required (not included in this profile).
- **Item x (Brand sticker):** Unresolved (not packed in this profile).
- **Item y (Coaster):** Unresolved (not packed in this profile).

#### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `member`, `first_order`, `courier`, `gift_wrap` | provides: conditional item inclusion]
2. Seal only when the box contains exactly the items required by the active order attributes.

#### Unresolved Uncertainty
- **Item e** may be required in scenarios where `gift_wrap` is true.
- **Items x and y** could depend on `member` or `first_order` (not tested in this profile).

#### Cited Evidence
- **R06:** Task failed after packing **a**, **b**, **d**, and **e** (reward 0 for **e**).
- **R06:** `gift_wrap` is false, ruling out **e** as required in this profile.
