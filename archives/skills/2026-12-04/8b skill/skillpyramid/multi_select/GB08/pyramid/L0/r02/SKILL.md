---
name: multi-select-gb08-r02
description: |
  Provisional Skill: Gift Box Packing Rules
---

### Provisional Skill: Gift Box Packing Rules

#### Applicability Rules
- **a (Tea):** Required when `first_order` is true.  
  *Evidence:* Included in the sealed box for a first-order customer (R02).  
  *Unresolved:* Could also depend on `birthday` or `courier` (no conflicting data yet).  

- **b (Cookies):** Required when `birthday` is true.  
  *Evidence:* Included in the sealed box for a birthday order (R02).  
  *Unresolved:* Could also depend on `first_order` or `gift_wrap` (no conflicting data yet).  

- **f (Extra cushioning pad):** Required when `courier` is true.  
  *Evidence:* Included in the sealed box for courier delivery (R02).  
  *Unresolved:* Could also depend on `first_order` or `gift_wrap` (no conflicting data yet).  

- **c (Birthday card):** Possibly required when `gift_wrap` is true.  
  *Evidence:* Excluded in this case (gift_wrap is false).  
  *Untested:* Could be required for birthdays regardless of `gift_wrap`, but no data confirms this.  

- **e (Decorative ribbon):** Possibly required when `gift_wrap` is true.  
  *Evidence:* Excluded in this case (gift_wrap is false).  
  *Untested:* Could be required for birthdays or other conditions.  

- **x (Brand sticker):** Possibly required for `member` true.  
  *Evidence:* Excluded in this case (member is false).  
  *Untested:* Could be required for first orders or other attributes.  

- **y (Coaster):** No clear rule established.  
  *Evidence:* Excluded in this case.  
  *Unresolved:* Could depend on unobserved attributes or be optional.  

#### Packing & Sealing Procedure
1. **Pack items** based on the following tentative rules:  
   - `pack(a)` if `first_order` is true.  
   - `pack(b)` if `birthday` is true.  
   - `pack(f)` if `courier` is true.  
2. **Seal** the box only after confirming the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Birthday card (c):** Could be required for birthdays regardless of `gift_wrap`, but no data confirms this.  
- **Decorative ribbon (e):** No evidence for or against its inclusion.  
- **Brand sticker (x):** No evidence for or against its inclusion.  
- **Coaster (y):** No evidence for or against its inclusion.  

#### Cited Trajectory
- **R02:** Birthday (`true`), first_order (`true`), courier (`true`), gift_wrap (`false`). Final box: `["a", "f", "b"]`.  

**Note:** This skill is provisional and must be validated against additional examples.
