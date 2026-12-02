---
name: multi-select-gb11-r08
description: |
  Gift Packing Skill with conditional item inclusion
---

## Gift Packing Skill with Conditional Item Inclusion

### Applicability Rules
- **d (Tasting sample)**: Required if `gift_wrap` is true (R08, step 1).
- **b (Cookies)**: Required if `first_order` is true (R08, step 2).

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap is true or first_order is true | provides: conditional item inclusion based on order attributes]
2. **Seal** the box only after confirming all required items are included (R08, step 5).

### Unresolved Uncertainty
- **Birthday card (c)**: Not included in this profile (`birthday` is false), but no explicit rule links it to attributes. May require further testing.
- **Other items (f, x, y)**: No evidence in this case to determine their inclusion conditions. May depend on unobserved attributes or exceptions.

### Notes
- The policy allows up to two attributes per item. This skill aligns with the observed profile (gift_wrap: true, first_order: true).
- A single example cannot establish universal rules; alternative explanations (e.g., `member` or `courier` influencing items) remain possible but untested here.
