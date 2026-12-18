

**Skill:**  
When evaluating the three conditions in order, the first true condition determines the promotion. The conditions are structured as follows:  
1. **(a AND b)** → "Double points" (first-time member).  
2. **(d)** → "CNY 20 off" (subtotal ≥ CNY 200).  
3. **(e OR f)** → "Free shipping" (store-brand item or Saturday order).  

If none of the conditions are met, the default is **"No promotion"**.  

**Instance-Specific Guidance:**  
- Prioritize **a AND b** for "Double points" (e.g., H06, H11, H19).  
- Use **d** for "CNY 20 off" if the subtotal meets the threshold (e.g., H04, H05, H08).  
- Apply **e OR f** for "Free shipping" if store-brand items or Saturday orders are present (e.g., H07, H18).  
- If all conditions are false (e.g., H03, H12), default to **"No promotion"**.  

**Unresolved Alternatives:**  
- The exact mapping of **e OR f** to "Free shipping" is not universally confirmed (e.g., H12).  
- Condition order might vary in edge cases (e.g., overlapping facts like a, d, and f).  
- "CNY 20 off" might override other conditions if d is evaluated first (e.g., H08).  

**Final Decision:**  
Evaluate conditions in the order **a AND b → d → e OR f**. Use the first true condition. If all are false, default to **"No promotion"**.