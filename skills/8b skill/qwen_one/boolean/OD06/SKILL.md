

Based on the provided historical submissions, the promotion rules can be inferred as follows:

### Skill for Promotion Selection
**Rule:**  
Evaluate the following conditions in order. The first true condition determines the promotion. If none are true, apply "No promotion."

1. **If (d and e)**: Apply **"Free shipping"**.  
   - *Reasoning:* Subtotal ≥ CNY 200 **and** store-brand item (e.g., H03, H12, H17).  
2. **If (a and c)**: Apply **"Free shipping"**.  
   - *Reasoning:* First-time customer (a) **and** app order (c) (e.g., H01, H20).  
3. **If (b and f)**: Apply **"Double points"**.  
   - *Reasoning:* Member (b) **and** Saturday order (f) (e.g., H06, H16).  
4. **Default**: "No promotion" (e.g., H04, H08, H09).  

### Key Observations
- **Free shipping** is prioritized for orders with **store-brand items** (e) and **subtotal ≥ CNY 200** (d), or **first-time customers** (a) placing orders via **app** (c).  
- **Double points** applies to **members** (b) on **weekends** (f), but only when other conditions are not met (e.g., H06).  
- **No promotion** is the default when none of the above conditions are satisfied (e.g., H04, H08).  

### Unresolved Alternatives
- **Conflicting cases**: H07 (Saturday, subtotal ≥ 200, app) triggered "Free shipping" despite not meeting (d and e) or (a and c). This suggests potential overlaps or missing conditions.  
- **Ambiguity in weekend promotions**: H05 and H11 (Saturday, subtotal ≥ 200) did not trigger "CNY 20 off," indicating the rule might require additional factors (e.g., store-brand items).  

This skill aligns with the majority of correct submissions but requires further validation for edge cases.