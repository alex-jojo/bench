

**Skill:**  
If the customer is a first-order user (a) and the subtotal is ≥ CNY 200 (d), apply **"Double points"**. If the order includes a store-brand item (e) and was placed on Saturday (f), apply **"Free shipping"**. If the customer is a member (b) and ordered via the app (c), apply **"CNY 20 off"**. If none of these conditions are met, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
1. **First check** for **a and d** (first order + subtotal ≥ 200). If true, use "Double points".  
2. **Next check** for **e and f** (store-brand + Saturday). If true, use "Free shipping".  
3. **Finally check** for **b and c** (member + app). If true, use "CNY 20 off".  
4. If all three conditions are false, default to **"No promotion"**.  

**Unresolved Alternatives:**  
- The conditions may involve **negations** (e.g., "not a and not d") or **different fact pairings** (e.g., "a and e" instead of "a and d").  
- The order of conditions could vary, affecting which promotion is applied first.  
- Conflicts arise when multiple conditions are true (e.g., a and d and e and f). The priority of conditions must be strictly followed.  

**Label:** "Double points" (if a and d are true), "CNY 20 off" (if b and c are true), "Free shipping" (if e and f are true), or "No promotion" (if none apply).