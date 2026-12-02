---
name: gift-box-packing-rules
description: |
  Gift box packing rules based on order attributes, reusing core item inclusion logic
---

### Skill: Gift Box Packing Rules Based on Order Attributes

**Applicability Rules:**
- **Item c (Birthday card):** Required when `birthday` is **true** (confirmed by R07, where `birthday: true` and item c was included).
- **Item e (Decorative ribbon):** Required when `birthday` is **true** (confirmed by R07, where `birthday: true` and item e was included).

**Procedure:**
1. [reuse skill: attribute-to-item-mapping | when: `gift_wrap`, `first_order`, `birthday`, `courier`, or `member` are evaluated | provides: conditional item inclusion rules]
2. **Pack** all items returned by the attribute-to-item-mapping skill.
3. **Seal** the box only after confirming all required items are included and no extras are present.

**Verification:**
- Confirm items are packed exactly when their corresponding attributes are true.
- Ensure no unneeded items are included.

**Constraints / Guardrails:**
- Items are required based on at most two attributes.
- `y` is never required for `gift_wrap` = false (confirmed in R01).
- `f` is always required for `courier` = true (confirmed in R03).

**Output:**
A list of items packed based on the evaluated attributes, with no extras or omissions.
