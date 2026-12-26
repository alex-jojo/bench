---
name: OD-od12-h06
description: |
  The example order has a first-time customer (a), app order (c), and subtotal ≥200 (d). The submitted label \"CNY 20 off\" was incorrect, indicating the correct promotion is not tied to the subtotal. The conditions likely prioritize **a (first order)** as the first true condition, triggering **\"Double points\"**.
---

The example order has a first-time customer (a), app order (c), and subtotal ≥200 (d). The submitted label "CNY 20 off" was incorrect, indicating the correct promotion is not tied to the subtotal. The conditions likely prioritize **a (first order)** as the first true condition, triggering **"Double points"**. 

**Skill:**  
If the customer is a first-time orderer (a), the promotion is **"Double points"**. If the order is via app (c) or subtotal ≥200 (d), these conditions are evaluated only if a is false. The default is **"No promotion"** if none apply.  

**Unresolved Alternative:**  
The conditions could also prioritize app orders (c) over first-time status (a), but the feedback rules out "CNY 20 off" and "Free shipping" in this case. The evidence supports "Double points" as the correct promotion.  

**Instance Guidance:**  
Check **a (first order)** first. If true, use **"Double points"**. Otherwise, evaluate **c (app)** or **d (subtotal)**.
