---
name: OD-od05-h18
description: |
  **Skill:**
---

**Skill:**  
When an order includes a store-brand item (`e`) and is placed on a weekend (`f`), apply **"CNY 20 off"**.  

**Observations from H18:**  
- `e` (store-brand item) and `f` (Saturday) are both true → triggers **"CNY 20 off"**.  
- Other conditions (e.g., `a` and `d` being true) are irrelevant due to evaluation order.  

**Unresolved Alternatives:**  
- Cannot confirm if other combinations (e.g., `a` + `d` → "Free shipping") are valid without testing.  
- No evidence rules out overlapping conditions (e.g., `e` + `f` + `a` + `d`).  

**Instance-Specific Guidance:**  
Prioritize `e` AND `f` for **"CNY 20 off"**. If this condition is false, evaluate subsequent conditions in order.
