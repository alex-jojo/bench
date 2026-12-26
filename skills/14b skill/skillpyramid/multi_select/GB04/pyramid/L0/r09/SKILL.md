---
name: multi-select-gb04-r09
description: |
  Gift-Packing Skill (Provisional)
---

### Gift-Packing Skill (Provisional)

**Applicability Rules**  
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **d (Tasting sample)**: Not required (observed as unneeded in this profile).  
- **e (Decorative ribbon)**: Uncertain (not packed in this case, but `gift_wrap` is true; requires further evidence).  
- **c (Birthday card)**: Not required (birthday is false).  
- **x (Brand sticker)**, **y (Coaster)**: No evidence of inclusion or exclusion.  

**Packing Procedure**  
1. Pack **a (Tea)** and **b (Cookies)** for first-time customers (`first_order: true`).  
2. Pack **f (Extra cushioning pad)** for courier delivery (`courier: true`).  
3. Avoid packing **d (Tasting sample)**.  
4. Seal only after confirming all required items are present and no extras.  

**Unresolved Uncertainty**  
- **e (Decorative ribbon)**: `gift_wrap: true` but not included in this failed attempt. Could be required or optional; need more data to confirm.  
- **Other items**: No evidence to determine inclusion/exclusion for `x`, `y`, or `e` in this profile.  

**Cited Evidence**  
- Trajectory R09: `first_order: true`, `gift_wrap: true`, `courier: true` → Required items: a, b, f. Unneeded item: d. Task failed due to incorrect final box.
