---
name: OD-od12-h18
description: |
  The example shows that when the order is placed through the app (c) and the merchandise subtotal is at least CNY 200 (d), the promotion is \"CNY 20 off\". This condition is checked first, overriding other potential conditions (e.g., first-order status or Saturday/Sunday day). The skill is that **app orders with a subtotal ≥ CNY 200 trigger \"CNY 20 off\"**.
---

The example shows that when the order is placed through the app (c) and the merchandise subtotal is at least CNY 200 (d), the promotion is "CNY 20 off". This condition is checked first, overriding other potential conditions (e.g., first-order status or Saturday/Sunday day). The skill is that **app orders with a subtotal ≥ CNY 200 trigger "CNY 20 off"**. 

**Unresolved alternatives**:  
- If the order is placed on Saturday/Sunday (f), does that override the "CNY 20 off" condition?  
- Could the "Double points" promotion apply if the first-order status (a) is true but the app condition (c) is also true?  

**Instance-specific guidance**:  
Check conditions in order. If the app (c) and subtotal (d) are both true, apply "CNY 20 off" immediately. Other conditions (e.g., first-order, Saturday/Sunday) are only evaluated if earlier conditions fail.
