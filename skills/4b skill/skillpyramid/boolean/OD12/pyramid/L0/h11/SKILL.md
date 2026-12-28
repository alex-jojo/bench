---
name: OD-od12-h11
description: |
  The example shows that when an order is placed on Saturday (f is true), the promotion is \"CNY 20 off\". This suggests that the second condition checks for the order day (f) and applies the promotion if it is true. However, the three conditions must collectively use all six facts (a, b, c, d, e, f), each exactly once.
---

The example shows that when an order is placed on Saturday (f is true), the promotion is "CNY 20 off". This suggests that the second condition checks for the order day (f) and applies the promotion if it is true. However, the three conditions must collectively use all six facts (a, b, c, d, e, f), each exactly once. 

**Key Insight**: The second condition is triggered by the order day (f), and the other facts (a, b, c, e) are used in a third condition that only applies if the first two are false. 

**Skill**: If the order is placed on Saturday (f is true), the promotion is "CNY 20 off". If not, check other conditions (e.g., first order, membership, app usage, or subtotal). 

**Unresolved Alternatives**: The third condition may involve combinations of facts (e.g., a, b, c, e), but its exact logic remains untested due to limited examples. 

**Instance-Specific Guidance**: Always check the order day (f) first, as it directly triggers "CNY 20 off" in this case. Other conditions (e.g., a, b, c, d) are secondary and depend on the order's other attributes.
