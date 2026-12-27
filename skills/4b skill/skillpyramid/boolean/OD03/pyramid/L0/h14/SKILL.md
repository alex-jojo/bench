---
name: OD-od03-h14
description: |
  The customer is a first-order customer (a = true) and included a store-brand item (e = true). The three conditions are evaluated in sequence, with the first true condition determining the promotion. Since the submitted label \"No promotion\" was incorrect, the correct promotion must be one of the other options. The first true condition is likely **(a)** (first order), which typically applies \"Double points\" as a promotion. The store-brand item (e) is a separate fact, but since the first condition is met, it is not evaluated.
---

The customer is a first-order customer (a = true) and included a store-brand item (e = true). The three conditions are evaluated in sequence, with the first true condition determining the promotion. Since the submitted label "No promotion" was incorrect, the correct promotion must be one of the other options. The first true condition is likely **(a)** (first order), which typically applies "Double points" as a promotion. The store-brand item (e) is a separate fact, but since the first condition is met, it is not evaluated. 

**Skill:**  
If the customer is a first-order (a = true), the promotion is **"Double points"**. If the order includes a store-brand item (e = true), the promotion is **"CNY 20 off"**. If the subtotal meets the threshold (d = true), the promotion is **"Free shipping"**. If none of these conditions apply, the default is **"No promotion"**.  

**Unresolved Alternative:**  
The store-brand item (e) could trigger "CNY 20 off" if the first condition is not (a). However, the first true condition is (a), so "Double points" is the correct promotion.
