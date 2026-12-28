---
name: OD-od07-h09
description: |
  The example's correct promotion was \"CNY 20 off,\" which aligns with the first true condition **a** (first order). The order met **a = true** (prior_completed_orders = 0), **b = true** (member), and **c = true** (app channel), but the first valid condition was **a**. This suggests that **a** maps to \"CNY 20 off,\" while **b** (member) and **c** (app) are untested possibilities.
---

The example's correct promotion was "CNY 20 off," which aligns with the first true condition **a** (first order). The order met **a = true** (prior_completed_orders = 0), **b = true** (member), and **c = true** (app channel), but the first valid condition was **a**. This suggests that **a** maps to "CNY 20 off," while **b** (member) and **c** (app) are untested possibilities. 

**Skill:**  
If the customer is a first-time order (**a = true**), the promotion is **"CNY 20 off"**. If **a = false**, check **b** (member) or **c** (app), but these remain unverified in this case. The default ("No promotion") applies only if all three conditions are false.  

**Unresolved Alternatives:**  
- **b** (member) or **c** (app) could also trigger "CNY 20 off" if the conditions are ordered differently.  
- The promotion for **f** (Saturday) is unclear, but the example's correct answer is tied to **a**.  

**Instance-specific Guidance:**  
Prioritize **a** (first order) first. If **a** is true, apply "CNY 20 off." Otherwise, evaluate **b** and **c** next, but their mappings remain unresolved.
