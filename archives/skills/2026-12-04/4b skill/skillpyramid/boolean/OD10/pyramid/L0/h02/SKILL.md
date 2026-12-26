---
name: OD-od10-h02
description: |
  The example input has a = true (first order), e = true (store-brand item), f = true (Saturday). The submitted label \"Double points\" was incorrect. This implies the first condition evaluated must not have been a or e. The only untested possibility is that the first condition was **f (Saturday)**, triggering \"CNY 20 off\".
---

The example input has a = true (first order), e = true (store-brand item), f = true (Saturday). The submitted label "Double points" was incorrect. This implies the first condition evaluated must not have been a or e. The only untested possibility is that the first condition was **f (Saturday)**, triggering "CNY 20 off". 

**Skill:**  
If the order is placed on Saturday (**f**), the promotion is **"CNY 20 off"**. This overrides other conditions like store-brand items or first orders.  

**Unresolved Alternative:**  
The first condition could be a combination of **e (store-brand item)** and **f (Saturday)**, but the feedback rules out "Double points", leaving "CNY 20 off" as the correct answer.  

**Instance-Specific Guidance:**  
Check if the order day is Saturday (**f**) first. If true, apply "CNY 20 off". Otherwise, evaluate other conditions.
