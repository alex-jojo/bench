---
name: OD-od05-h03
description: |
  The order has a merchandise subtotal of CNY 218 (≥200), triggering the \"CNY 20 off\" promotion. The customer is a member (b), but the first condition (a) is false. The order was placed via the website (c is false), and the order day is Wednesday (f is false). The three conditions are evaluated in order: a (false), then d (true), so \"CNY 20 off\" applies. The remaining facts (b, c, e, f) are not part of the conditions but are used in the problem's structure.
---

The order has a merchandise subtotal of CNY 218 (≥200), triggering the "CNY 20 off" promotion. The customer is a member (b), but the first condition (a) is false. The order was placed via the website (c is false), and the order day is Wednesday (f is false). The three conditions are evaluated in order: a (false), then d (true), so "CNY 20 off" applies. The remaining facts (b, c, e, f) are not part of the conditions but are used in the problem's structure.  

**Skill:**  
If the merchandise subtotal is ≥200 (d), apply "CNY 20 off" **before** checking membership status (b) or other conditions.  

**Instance-specific guidance:**  
- **d (subtotal ≥200)** takes precedence over membership (b) in this case.  
- Unresolved: Could "Double points" apply if d is false and b is true? (Not tested in this example.)  

**Unresolved alternative:**  
The conditions may involve a combination of facts (e.g., b and e) but the example confirms d is the first true condition.
