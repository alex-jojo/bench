---
name: multi-select-gb05-r06
description: |
  Gift-Packing Skill with Conditional Item Inclusion
---

### Gift-Packing Skill (Provisional)

**Item Inclusion Conditions (based on R06, task profile-27):**

| Item | Applicability | Observations | Notes |
|------|---------------|--------------|-------|
| **a (Tea)** | Always required | Packed in successful attempt | No exclusion conditions observed |
| **b (Cookies)** | Always required | Packed in successful attempt | No exclusion conditions observed |
| **c (Birthday card)** | Delegated to reuse skill | Determined by `birthday` attribute | Handled by conditional-gift-item-inclusion |
| **d (Tasting sample)** | Not required | Not packed in R06 | No evidence of inclusion |
| **e (Decorative ribbon)** | Delegated to reuse skill | Determined by `gift_wrap` attribute | Handled by conditional-gift-item-inclusion |
| **f (Extra cushioning pad)** | Delegated to reuse skill | Determined by `courier` attribute | Handled by conditional-gift-item-inclusion |
| **x (Brand sticker)** | Not required | Not packed in R06 | No evidence of inclusion |
| **y (Coaster)** | Not required | Not packed in R06 | No evidence of inclusion |

**Packing Procedure:**
1. Pack `a` (Tea) and `b` (Cookies) unconditionally.
2. [reuse skill: conditional-gift-item-inclusion | when: evaluating order attributes | provides: standard conditional item inclusion]
3. Seal the box when all required items are included.

**Unresolved Uncertainty:**
- **d**, **x**, and **y** remain unobserved and not packed in any recorded episodes.
- **a** and **b** are assumed always required, but their inclusion could depend on unobserved attributes (e.g., `first_order` or `member`).
- The reuse skill ensures consistent handling of `c`, `e`, and `f` based on `birthday`, `gift_wrap`, and `courier` attributes.
