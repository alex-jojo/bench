---
name: multi-select-gb01-r15
description: |
  Skill: Gift Packing for Courier Delivery (No Birthday, No Gift Wrap)
---

```markdown
### Skill: Gift Packing for Courier Delivery (No Birthday, No Gift Wrap)
**Applicability:**
- **a (Tea)**: Required when courier delivery is true and no birthday card is needed.
- **b (Cookies)**: Required when courier delivery is true and no birthday card is needed.
- **d (Tasting sample)**: Required when courier delivery is true and no birthday card is needed.
- **f (Extra cushioning pad)**: Required when courier delivery is true and no birthday card is needed.
- **c (Birthday card)**: Never required when birthday is false.
- **x (Brand sticker)**: Untested possibility; may be required for courier delivery but not confirmed.
- **y (Coaster)**: Untested possibility; may be required for courier delivery but not confirmed.
- **e (Decorative ribbon)**: Never required when gift wrap is false.
- **g (Other items)**: Not applicable (no item 'g' in shelf).

**Packing and Sealing Procedure:**
1. Pack **a**, **b**, **d**, **f** if courier is true and birthday is false.
2. Seal only after confirming all required items are packed (no extra items).
3. If courier is true, consider **x** or **y** as potential additions (unconfirmed).

**Unresolved Uncertainty:**
- **x (Brand sticker)** and **y (Coaster)** may be required for courier delivery but are not confirmed in this trajectory. A successful episode with courier: true and birthday: false must include these items to meet task_success criteria.
- The absence of **x** and **y** in this episode’s sealed box (task_success: false) suggests they might be required, but this remains unverified.
```
