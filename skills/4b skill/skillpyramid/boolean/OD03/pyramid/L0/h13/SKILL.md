---
name: OD-od03-h13
description: |
  The example input has the following facts:
---

The example input has the following facts:  
- **c (App)**: true  
- **d (subtotal ≥ 200 CNY)**: true  
- **e (store-brand item)**: true  
- **a (first order)**: false  
- **b (member)**: false  
- **f (Saturday/Sunday)**: false  

The three conditions must collectively use all six facts exactly once. A plausible structure is:  
1. **(a OR b)** → "Double points"  
2. **(c AND d)** → "CNY 20 off"  
3. **(e OR f)** → "Free shipping"  

**Evaluation**:  
- Condition 1: **a OR b** is false (both a and b are false).  
- Condition 2: **c AND d** is true (both c and d are true).  
- Condition 3: **e OR f** is true (e is true, f is false).  

Since **Condition 2** is the first true condition, the promotion is **"CNY 20 off"**.  

**Feedback**: The submitted label "No promotion" was incorrect. The correct promotion is **"CNY 20 off"**.  

**Skill**:  
- **Conditions**:  
  1. If (a OR b) → "Double points"  
  2. If (c AND d) → "CNY 20 off"  
  3. If (e OR f) → "Free shipping"  
- **Default**: "No promotion"  

**Unresolved Alternatives**:  
- The conditions could be structured differently (e.g., prioritizing e or f first), but the given facts and order of evaluation (Condition 2) confirm "CNY 20 off" as the correct promotion.
