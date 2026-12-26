---
name: OD-od10-h17
description: |
  The conditions evaluate as follows:
---

The conditions evaluate as follows:  
- **Condition 1 (a)**: False (customer has 2 prior orders).  
- **Condition 2 (b AND c AND d)**: False (subtotal is 86 CNY < 200).  
- **Condition 3 (e OR f)**: False (no store-brand items, order on Wednesday).  

All conditions fail, so the **default "No promotion"** applies.  

**Feedback**: The submitted label "Double points" was incorrect. The correct promotion is **"No promotion"**.  

**Skill**:  
- **Rules out**: "Double points" when no conditions are met.  
- **Unresolved**: "CNY 20 off" or "Free shipping" could apply if conditions were met, but no evidence supports them here.  
- **Instance-specific guidance**: Check if subtotal ≥200 or order day is weekend for "CNY 20 off"/"Free shipping".  

**Markdown Skill**:  
If no conditions (a, b+c+d, e/f) are met, apply "No promotion". Otherwise, use first true condition.
