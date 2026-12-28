---
name: OD-od02-h06
description: |
  The order meets condition **a** (first order) and **f** (Saturday), but the first true condition is **a**, triggering \"Double points\".
---

The order meets condition **a** (first order) and **f** (Saturday), but the first true condition is **a**, triggering "Double points". 

**Skill:**  
If the customer's first order (a) is true, the promotion is "Double points".  

**Unresolved alternatives:**  
- The condition **b** (member) is true, but it is not part of the first true condition.  
- The order day (f) is true, but it is not checked before **a**.  

**Instance-specific guidance:**  
Check **a** first. If true, apply "Double points". Otherwise, proceed to other conditions.
