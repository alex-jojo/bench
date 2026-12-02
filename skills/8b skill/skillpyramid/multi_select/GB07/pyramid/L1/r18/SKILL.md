---
name: multi-select-gb07-r18
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes  

#### Applicability Rules  
- **Item c (Birthday card)**: [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack item c]  
- **Item b (Cookies)**: [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack item b]  
- **Item a (Tea)**: [reuse skill: conditional-item-inclusion | when: member is true | provides: pack item a]  
- **Item f (Extra cushioning pad)**: [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack item f]  
- **Items d (Tasting sample), e (Decorative ribbon), x (Brand sticker), y (Coaster)**: **Never required** in this profile.  

#### Packing & Sealing Procedure  
1. Call the `conditional-item-inclusion` skill for each item and attribute pair defined in Applicability Rules.  
2. Use `pack(item)` for each required item, adding one unit per call.  
3. Call `seal()` only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty  
- **Item b (Cookies)**: Could depend on `member` or `courier` instead of `first_order`.  
- **Item a (Tea)**: May be a default item for members, not strictly tied to `member`.  
- **Item f (Extra cushioning pad)**: Could be required for all courier orders, not just `courier` = true.  
- **Item d, e, x, y**: May be required in other profiles (e.g., `gift_wrap` = true) but not tested here.  

#### Cited Evidence  
- Trajectory R18: `birthday` = true, `first_order` = true, `member` = true, `courier` = true, `gift_wrap` = false.  
- Successful box includes `b`, `f`, `a`, `c` and excludes `d`, `e`, `x`, `y`.
