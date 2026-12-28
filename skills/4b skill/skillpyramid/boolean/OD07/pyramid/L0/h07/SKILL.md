---
name: OD-od07-h07
description: |
  The conditions for promotions are evaluated in order. For the given order:
---

The conditions for promotions are evaluated in order. For the given order:  
- **a** (first order) is false (prior orders = 2).  
- **b** (Member) is false (membership = "Regular customer").  
- **c** (app order) is false (channel = "Website").  
- **d** (subtotal ≥ CNY 200) is false (subtotal = CNY 86).  
- **e** (store-brand item) is false (brands = "Third-party brands only").  
- **f** (Saturday/Sunday) is false (order day = Wednesday).  

Since **none of the three conditions** are true, the **default** ("No promotion") applies. The submission "CNY 20 off" was incorrect because the conditions for that promotion (e.g., subtotal ≥ CNY 200 or store-brand items) were not met.  

**Skill:**  
If all six facts are false, the default promotion ("No promotion") is applied. Unresolved alternative: A condition might have been misinterpreted (e.g., "store-brand item" could be ambiguous if brands are not explicitly listed).  

**Instance-specific guidance:**  
- Always verify that all facts are explicitly checked against the order data.  
- Ensure no fact is reused across conditions, as each fact must appear exactly once.
