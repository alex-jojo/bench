---
name: OD-od07-h13
description: |
  The customer is a \"Member\" (b) and the order was placed on **Saturday** (f). The three conditions are evaluated in order. Since **a** (first order) is false, **c** (app) is false, **d** (subtotal ≥200) is false, and **e** (store-brand item) is false, the only true condition is **f** (Saturday). This triggers the \"Free shipping\" promotion. The submitted label \"No promotion\" was incorrect, confirming that **Free shipping** is the correct promotion.
---

The customer is a "Member" (b) and the order was placed on **Saturday** (f). The three conditions are evaluated in order. Since **a** (first order) is false, **c** (app) is false, **d** (subtotal ≥200) is false, and **e** (store-brand item) is false, the only true condition is **f** (Saturday). This triggers the "Free shipping" promotion. The submitted label "No promotion" was incorrect, confirming that **Free shipping** is the correct promotion.  

**Skill:**  
If the order is placed on **Saturday** (f), apply **Free shipping**.  
**Unresolved Alternative:** Could the "Double points" promotion also apply for being a member (b)? Feedback rules out "No promotion" but does not confirm other options.  
**Instance Guidance:** Prior orders (a) and app (c) are irrelevant here; focus on **Saturday** (f) and **member status** (b) for promotion eligibility.
