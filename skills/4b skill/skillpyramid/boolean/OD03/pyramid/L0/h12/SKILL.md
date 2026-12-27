---
name: OD-od03-h12
description: |
  **Skill:**
---

**Skill:**  
The promotion is determined by checking conditions in order:  
1. If the customer is a "Member" and placed the order through the app (**b and c**), apply **"CNY 20 off"**.  
2. If the merchandise subtotal is at least CNY 200 (**d**), apply **"Free shipping"**.  
3. If the order includes a store-brand item (**e**) or was placed on Saturday/Sunday (**f**), apply **"Double points"**.  
Default: **"No promotion"**.  

**Observations:**  
- In the example, the customer is a "Member" (**b**) and used the app (**c**), satisfying condition 1. Thus, **"CNY 20 off"** was applied.  
- The subtotal (86 CNY) and product brands (third-party) do not trigger conditions 2 or 3.  

**Unresolved Alternatives:**  
- If the customer were a "Regular customer" (not a member), condition 1 would not apply, but other conditions (e.g., d or e/f) might.  
- If the order included a store-brand item or was placed on weekends, condition 3 would override earlier conditions.  

**Instance-Specific Guidance:**  
Check **b and c** first. If true, apply "CNY 20 off". Otherwise, evaluate **d**, then **e or f**. Default to "No promotion" if none apply.
