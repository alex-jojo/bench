

Based on the historical submissions and feedback, the skill can be inferred as follows:

**Skill:**  
If the order includes a store-brand item (e) and the subtotal is at least CNY 200 (d), apply **"CNY 20 off"**. If the order is placed on Saturday/Sunday (f) via the app (c), apply **"Free shipping"**. If the customer is a member (b) with no prior orders (a), apply **"Double points"**. Otherwise, default to **"No promotion"**.

**Instance-Specific Guidance:**  
- **CNY 20 off** is triggered by **e AND d**.  
- **Free shipping** is triggered by **c AND f**.  
- **Double points** is triggered by **a AND b**.  
- **No promotion** is the default when none of the above conditions apply.  

**Unresolved Alternatives:**  
- H05 and H09 suggest edge cases where the default might not align with feedback, possibly due to unaccounted conditions (e.g., membership tiers or app-specific rules).  
- The interaction between **e** and **f** (e.g., store-brand items on weekends) requires further validation.  

This skill prioritizes **e AND d** for discounts, **c AND f** for shipping, and **a AND b** for loyalty rewards, with clear prioritization of conditions.