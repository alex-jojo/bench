

**Skill:**  
If the order is placed via the **website** and on a **weekend** (Saturday/Sunday) **or** includes a **store-brand item**, apply **"Free shipping"**.  
If it's the **first order**, the customer is a **Member**, and the order was placed via the **app**, apply **"Double points"**.  
If the **merchandise subtotal is at least CNY 200** and includes a **store-brand item**, apply **"CNY 20 off"**.  
Otherwise, apply **"No promotion"**.  

**Supporting Trajectory IDs:**  
- **H01, H02, H06, H11, H15, H19** align with "Free shipping" on weekends or with store-brand items.  
- **H01, H12** align with "Double points" for first-time Members using the app.  
- **H12, H18** align with "CNY 20 off" for store-brand items with sufficient subtotal.  

**Unresolved Alternatives:**  
- **H03** (website, store-brand, CNY 218, first order, Member) correctly applied "No promotion," conflicting with the "Free shipping" rule. This suggests the weekend/store-brand condition may have exceptions (e.g., subtotal ≥200 overrides).  
- **H12** (first order, Member, app, no store-brand) correctly applied "CNY 20 off," suggesting the "CNY 20 off" rule may not strictly require a store-brand item.  

**Instance-Specific Guidance:**  
Prioritize "Free shipping" for weekend/website orders or store-brand items. If "CNY 20 off" applies, ensure it overrides other conditions. Verify "Double points" only for first-time Members using the app.