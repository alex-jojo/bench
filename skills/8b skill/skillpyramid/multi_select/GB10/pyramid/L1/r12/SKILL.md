---
name: multi-select-gb10-r12
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Reuse
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Reuse

#### Applicability Rules:
- **Item `f` (Extra cushioning pad):** Required **if** `courier` is true.  
  - *Evidence:* In trajectory `R12`, `courier: true` and `f` was packed. No conflicting examples exist in this dataset.  
  - *Unresolved:* Could also be required for other attributes (e.g., `first_order`), but no evidence supports this.  

- **Item `a` (Tea) and `b` (Cookies):** Always included in boxes unless explicitly excluded.  
  - *Evidence:* Both were packed in `R12` despite `birthday: false`, `member: false`, `first_order: false`, and `gift_wrap: false`.  
  - *Unresolved:* Could be conditional on unobserved attributes (e.g., `member` or `first_order`) or standard packing rules not tied to order attributes.  

- **Items `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `x` (Brand sticker), `y` (Coaster):** Not included in this example.  
  - *Evidence:* None of these items were packed in `R12`.  
  - *Unresolved:* May depend on attributes like `birthday` or `gift_wrap`, but no examples exist to confirm.  

#### Packing and Sealing Procedure:
1. **Check** if `gift_wrap` is true. If yes, [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: packing a, b, f].  
2. **Pack** item `f` (Extra cushioning pad) if `courier` is true.  
3. **Seal** the box only after confirming the box contains exactly the required items (no more, no fewer).  

#### Unresolved Uncertainty:
- The inclusion of `a` and `b` may depend on unobserved attributes (e.g., `member`, `first_order`) or standard packing rules not tied to order attributes.  
- The absence of `c`, `d`, `e`, `x`, and `y` in `R12` does not rule out their use in other profiles (e.g., `birthday: true` or `gift_wrap: true`).  

#### Cited Evidence:
- Trajectory `R12`: `courier: true` → `f` was packed; `a` and `b` were included regardless of other attributes.
