

### Skill: Promotion Rule Inference Based on Order Characteristics

**Rule:**  
Evaluate the order based on the following conditions in order:  
1. **If the subtotal is ≥ CNY 200 (d), apply "Free shipping".**  
2. **If the order includes a store-brand item (e) and was placed via the app (c), apply "CNY 20 off".**  
3. **If the customer is a member (b) and placed via the app (c), apply "Double points".**  
4. **Otherwise, apply "No promotion".**

**Explanation:**  
The promotion is determined by checking the order's attributes in sequence. The first condition that applies dictates the promotion. For example:  
- **Free shipping** is applied if the subtotal meets the threshold (d).  
- **CNY 20 off** is applied for store-brand items placed via the app (e and c).  
- **Double points** is applied for members who placed orders via the app (b and c).  
- If none of the above, "No promotion" is the default.  

**Unresolved Alternatives:**  
- Cases where the subtotal is ≥200 but the order day is not Saturday/Sunday (e.g., H02) still apply "Free shipping", suggesting the condition for free shipping is solely based on the subtotal, not the day.  
- Some cases (e.g., H13) contradict the rule, but these may be exceptions or errors in the data.  

**Example Application:**  
For an order with a subtotal of 218 (d), store-brand item (e), and app placement (c), the promotion is **"Free shipping"** (condition 1).  
For an order with a store-brand item (e) and app placement (c), but a subtotal <200, the promotion is **"CNY 20 off"** (condition 2).  
For a member (b) with app placement (c), the promotion is **"Double points"** (condition 3).  
For all other cases, **"No promotion"** is applied.