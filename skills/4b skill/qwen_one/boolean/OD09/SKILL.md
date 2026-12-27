

### Skill: Promotion Rules Based on Membership, Channel, Subtotal, and Day

**Conditions:**
1. **If the order is placed on Saturday or Sunday (f is true)** → **"CNY 20 off"**
2. **If the customer is a member (b is true) and ordered through the app (c is true) and the subtotal is ≥ CNY 200 (d is true) and the order is not on Saturday/Sunday (f is false)** → **"Double points"**
3. **If the customer is a first-time order (a is true)** → **"Double points"**
4. **Default**: **"No promotion"**

**Explanation:**
- **"CNY 20 off"** applies when the order is on weekends (Saturday/Sunday) regardless of other factors.
- **"Double points"** is triggered for members ordering via the app with a subtotal of at least CNY 200 on weekdays, or for first-time orders.
- **"No promotion"** is the fallback when none of the above conditions are met.

**Unresolved Alternatives:**
- The default "No promotion" may sometimes conflict with cases where "Double points" is intended, but the rules prioritize the conditions in order.  
- The exact logic for "Double points" in first-time orders (a is true) is not fully clarified by the data, but it aligns with the correct feedback for H06.  

**Instance-Specific Guidance:**
- Prioritize **"CNY 20 off"** for weekend orders (Saturday/Sunday) and **"Double points"** for member app orders with a subtotal ≥ CNY 200 on weekdays.  
- First-time orders (a is true) are treated as a separate case for "Double points".