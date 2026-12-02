---
name: OD-od05-h03
description: |
  **Skill:**
---

**Skill:**  
When the merchandise subtotal is ≥ CNY 200 (**d**) and the order includes a store-brand item (**e**), the promotion is **"CNY 20 off"** if **d** is evaluated first. However, the evidence here confirms **d** (subtotal ≥200) directly triggers "CNY 20 off" in this instance. The presence of **e** (store-brand item) does not override this outcome.  

**Instance Guidance:**  
- **Confirmed:** "CNY 20 off" applies when **d** is true (subtotal ≥200) and **e** is also true.  
- **Unresolved:** Could **e** (store-brand item) independently trigger a different promotion (e.g., "Free shipping") if **d** were false? This remains untested in this case.  

**Label Mapping:**  
Conditions: **d** (subtotal ≥200) → "CNY 20 off"; **e** (store-brand item) → unresolved; **f** (weekend) → false. Default: "No promotion".
