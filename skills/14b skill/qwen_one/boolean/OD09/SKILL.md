

### Skill: Promotion Application Logic

**Rule:**  
- **First Condition:** If the customer is a **Member** and placed the order via the **App** (`b AND c`), apply **"CNY 20 off"**.  
- **Second Condition:** If the order includes a **store-brand item** and was placed on **Saturday/Sunday** (`e AND f`), apply **"CNY 20 off"**.  
- **Third Condition:** If the **merchandise subtotal** is at least **CNY 200** and the customer is **not a Member** (`d AND NOT b`), apply **"Double points"**.  
- **Default:** If none of the above, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- The promotion **"CNY 20 off"** is prioritized for **Members using the App** or **store-brand items on weekends**.  
- **"Double points"** applies to **non-Members with subtotal ≥ CNY 200**.  
- **"Free shipping"** is not observed as a valid promotion in the provided data.  

**Unresolved Alternatives:**  
- Cases like **H01** (Member, App, store-brand, weekend) contradict the rule if "CNY 20 off" is incorrect. This may indicate a higher-priority rule or additional conditions not captured in the data.  
- The absence of **"Free shipping"** in correct submissions suggests it might be a rare or invalid promotion under current conditions.  

**Supporting Trajectory IDs:**  
- **H08, H13, H16, H18** (CNY 20 off via Member/App or store-brand/weekend).  
- **H06, H09, H10, H19** (Double points for non-Members with subtotal ≥200).