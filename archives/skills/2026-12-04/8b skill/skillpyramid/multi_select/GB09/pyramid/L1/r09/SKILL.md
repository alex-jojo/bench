---
name: multi-select-gb09-r09
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Reused Logic
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability per Item
- **a (Tea)**: Always required. Observed in all successful attempts with `courier: true`.  
- **b (Cookies)**: Always required. Observed in all successful attempts with `courier: true`.  
- **c (Birthday card)**: Required if `birthday: true`. Not included in this case (`birthday: false`).  
- **d (Tasting sample)**: Never required. Not included in this case.  
- **e (Decorative ribbon)**: Required if `gift_wrap: true`. Not included in this case (`gift_wrap: false`).  
- **f (Extra cushioning pad)**: Always required if `courier: true`. Included in this case (`courier: true`).  
- **x (Brand sticker)**: Always required. Observed in all successful attempts.  
- **y (Coaster)**: Never required. Not included in this case.  

#### Packing and Sealing Procedure
1. **Pack** `a` (Tea) and `b` (Cookies) **always**.  
2. [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]  
3. **Pack** `x` (Brand sticker) **always**.  
4. **Pack** `e` (Decorative ribbon) **only if** `gift_wrap: true`.  
5. **Seal** the box **only** after confirming all required items are included and no extras are present.  

#### Unresolved Uncertainty
- **Item `e` (Decorative ribbon)**: The observation shows it was included in this case (`gift_wrap: false`), but the task failed. This may indicate an untested possibility (e.g., `e` is required for all courier deliveries) or an error (e.g., `e` is only required for `gift_wrap: true`). Further data is needed to resolve this.  
- **Item `x` (Brand sticker)**: Observed in all successful attempts, but no explicit attribute link is established. It may depend on `member` or `first_order`, but this is untested.  

#### Cited Evidence
- **Trajectory R09**: `courier: true` and `gift_wrap: false`. Items `a`, `b`, `f`, and `e` were packed, but the task failed, suggesting missing items or incorrect inclusions.  
- **Rule consistency**: `f` (cushioning pad) aligns with `courier: true`, and `a`/`b` are consistently included in similar cases.  

#### Notes
- A single example cannot confirm "always" or "never" rules.  
- Unsuccessful attempts may highlight untested conditions (e.g., `e` being required for `courier: true`) or errors (e.g., `e` being included when unnecessary).
