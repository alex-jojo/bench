---
name: OD-od10-h04
description: |
  The correct promotion for this order is **\"Double points\"**.
---

The correct promotion for this order is **"Double points"**. 

**Analysis**:  
The customer's first order (a = true) triggers the first condition, which maps to "Double points". The submitted label "CNY 20 off" was incorrect because the first condition (a) is true, overriding other potential conditions. 

**Skill**:  
If the customer is a first order (a = true), the promotion is **"Double points"**.  
**Untested possibility**: A store-brand item (e) might trigger "CNY 20 off" if the first condition were false, but this case confirms that "a" takes precedence.  
**Instance-specific guidance**: Always check the first condition (a) first, as it overrides other rules.
