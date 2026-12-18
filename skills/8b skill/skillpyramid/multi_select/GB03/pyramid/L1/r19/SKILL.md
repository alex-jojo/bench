---
name: multi-select-gb03-r19
description: |
  Gift Box Packing Skill with Conditional Item Inclusion
---

## Gift Box Packing Skill

### Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
  *Tested in R19 (birthday: true, included in box).*
- **a (Tea)**: Always required.  
  *Tested in R19 (included in box, no attribute dependency).*
- **b (Cookies)**: Always required.  
  *Tested in R19 (included in box, no attribute dependency).*
- **y (Coaster)**: Never required.  
  *Tested in R19 (included but rewarded 0, unneeded).*

### Packing & Sealing Procedure
1. Pack `c` if `birthday` is true.  
2. [reuse skill: conditional-include-e-f | when: gift_wrap=true or courier=true | provides: e/f based on attributes]  
3. Always pack `a` and `b`.  
4. Avoid packing `y`.  
5. Seal only when the box contains exactly `c`, `a`, `b`, and the items from the conditional inclusion (e/f as applicable).

### Unresolved Uncertainty
- **x (Brand sticker)**: Unresolved.  
  *Not packed in R19 (member: true, courier: true), but absence may or may not indicate error.*  
- **a** and **b** may always be required, but this is untested.  
  *Their inclusion in R19 (with no attribute dependency) suggests a possible universal rule, but no evidence rules it out.*
