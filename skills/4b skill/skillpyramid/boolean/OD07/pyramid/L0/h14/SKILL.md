---
name: OD-od07-h14
description: |
  The example order includes a store-brand item (e) and was placed on Saturday (f). The submitted label \"Double points\" was incorrect, indicating that the first condition (likely involving e or f) was not the correct promotion. Evaluating the conditions in order, the first true condition must be one that applies to either e or f. Since the correct promotion is not \"Double points,\" the conditions likely prioritize Saturday orders (f) over store-brand items (e) for promotions. Thus, the correct promotion is **Free shipping** for Saturday orders.
---

The example order includes a store-brand item (e) and was placed on Saturday (f). The submitted label "Double points" was incorrect, indicating that the first condition (likely involving e or f) was not the correct promotion. Evaluating the conditions in order, the first true condition must be one that applies to either e or f. Since the correct promotion is not "Double points," the conditions likely prioritize Saturday orders (f) over store-brand items (e) for promotions. Thus, the correct promotion is **Free shipping** for Saturday orders. 

**Skill:**  
If an order is placed on Saturday (f), apply "Free shipping". If the order includes a store-brand item (e) but not on Saturday, apply "CNY 20 off". Otherwise, use the default "No promotion".  

**Instance-specific guidance:**  
- **Saturday orders (f):** "Free shipping" is the correct promotion.  
- **Store-brand items (e):** "CNY 20 off" applies if not covered by other conditions.  
- **Default:** "No promotion" when none of the conditions are met.  

**Unresolved alternatives:**  
- If the order includes both e and f, the conditions may prioritize f over e.  
- The default "No promotion" is used only when all three conditions are false.
