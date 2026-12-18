---
name: multi-select-gb01-r01
description: |
  Gift-Packing Skill: Provisional Inclusion Rules with Conditional Item Inclusion
---

## Gift-Packing Skill: Provisional Inclusion Rules with Conditional Item Inclusion

### Applicability Rules
- **a (Tea)**: Required when `member` is true.  
  *Evidence*: In R01 (`member`: true), Tea was included.  
  *Unresolved*: No other examples to confirm if `member` is the sole condition.

- **b (Cookies)**: Required when `first_order` is false.  
  *Evidence*: In R01 (`first_order`: false), Cookies were included.  
  *Unresolved*: Could depend on other attributes (e.g., `gift_wrap`), but not tested here.

- **c (Birthday card)**: [reuse skill: conditional-item-inclusion | when: `birthday` = true | provides: birthday card inclusion]
- **e (Decorative ribbon)**: [reuse skill: conditional-item-inclusion | when: `gift_wrap` = true | provides: decorative ribbon inclusion]
- **f (Extra cushioning pad)**: [reuse skill: conditional-item-inclusion | when: `courier` = true | provides: cushioning pad inclusion]

### Packing & Sealing Procedure
1. Use `pack(item)` for required items based on the above rules.  
2. Call `seal()` only when the box contains exactly the required items (no extras, no omissions).  
3. Ensure no more than 12 calls are used, including `seal()`.

### Unresolved Uncertainty
- The inclusion of items **d, x, y** depends on attributes not fully tested in this trajectory (e.g., `gift_wrap`).  
- The rules for **a, b** are based on a single example and may require validation with additional data.  
- No evidence rules out alternative conditions (e.g., `gift_wrap` might interact with other attributes).
