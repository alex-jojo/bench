---
name: OD-od04-h18
description: |
  **Skill for Instance H18**
---

**Skill for Instance H18**  
- **Observations**:  
  - `a` (first order) is **true** (prior orders = 0).  
  - `b` (membership = "Member") is **false** (status = "Regular customer").  
  - `c` (placed via app) is **false** (channel = "Website").  
  - `d` (subtotal ≥ CNY 200) is **false** (subtotal = CNY 86).  
  - `e` (store-brand item) is **false** (brands = "Third-party only").  
  - `f` (weekend order) is **false** (day = "Wednesday").  

- **Condition Evaluation**:  
  - **Condition 1**: Likely requires `a AND c AND d` → **false** (fails on `c` and `d`).  
  - **Condition 2**: Likely requires `e OR f` → **false** (both `e` and `f` are false).  
  - **Condition 3**: Likely requires `b OR d` → **false** (both `b` and `d` are false).  
  - **Default**: "No promotion" applies.  

- **Conclusion**:  
  The submitted label "Free shipping" is invalid. None of the conditions are met, so the correct label is **"No promotion"**.  

- **Unresolved Alternatives**:  
  - The exact logic of the three conditions is unclear, but they must collectively use all six facts.  
  - Future cases should prioritize checking if any condition includes `a` (first order) with other facts like `c` or `d`.  

**Instance-Specific Guidance**:  
If an order is the customer’s first (`a`), has no store-brand items (`e`), and lacks sufficient subtotal (`d`), default to "No promotion" unless a condition explicitly includes `a` with other untested facts.
