---
name: multi-select-gb08-r04
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules
- **Item d (Tasting sample)**: Required when `courier` is true.  
  *Evidence*: Included in the sealed box for an order with `courier: true`.  
  *Unresolved*: No data to confirm if this rule applies universally.  

- **Item a (Tea)**: Required when `member` is true.  
  *Evidence*: Included in the sealed box for an order with `member: true`.  
  *Unresolved*: Could also depend on `first_order` or `gift_wrap`.  

- **Item f (Extra cushioning pad)**: Required when `courier` is true.  
  *Evidence*: Included in the sealed box for an order with `courier: true`.  
  *Unresolved*: Could also depend on `member` or `first_order`.  

- **Item b (Cookies)**: Required when `first_order` is false.  
  *Evidence*: Included in the sealed box for an order with `first_order: false`.  
  *Unresolved*: Could also depend on `member` or `gift_wrap`.  

- **Item c (Birthday card)**: Required only if `birthday` is true.  
  *Evidence*: Excluded in this case (`birthday: false`).  
  *Unresolved*: No data to confirm if this rule applies universally.  

- **Item e (Decorative ribbon)**: Required only if `gift_wrap` is true.  
  *Evidence*: Excluded in this case (`gift_wrap: false`).  
  *Unresolved*: No data to confirm if this rule applies universally.  

- **Item x (Brand sticker)**: Untested possibility.  
  *Evidence*: Not included in this case.  
  *Unresolved*: Could be required under unspecified conditions or never required.  

- **Item y (Coaster)**: Untested possibility.  
  *Evidence*: Not included in this case.  
  *Unresolved*: Could be required under unspecified conditions or never required.  

#### Packing and Sealing Procedure
1. **Pack items** based on the above rules (e.g., `d`, `a`, `f`, `b` for this profile).  
2. **Seal** the box only after confirming all required items are included and no extras are present.  

#### Unresolved Uncertainty
- The conditions for `x` and `y` remain untested.  
- Overlapping conditions (e.g., `courier` triggering both `d` and `f`) require further validation.  
- Rules for `a`, `b`, `f` may depend on combinations of attributes not fully explored.  

#### Cited Evidence
- **Trajectory R04**: Final box includes `d`, `a`, `f`, `b` for `courier: true`, `member: true`, `first_order: false`, `gift_wrap: false`, and `birthday: false`.  
- **Excluded items**: `c`, `e`, `x`, `y` align with `birthday: false`, `gift_wrap: false`, and untested rules.
