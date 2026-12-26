

### Skill for Future Cases

**Rule:**  
Promotions are applied based on these conditions in order:  
1. **Free shipping** if the order includes a store-brand item **and** is the customer's first order (`a AND e`).  
2. **Free shipping** if the merchandise subtotal is ≥ CNY 200 **and** the order was placed via app or is the customer's first order (`d AND (a OR c)`).  
3. **Double points** if the customer is a member **and** the order was placed on a weekend (`b AND f`).  
Default: **No promotion** if none of the above apply.  

**Instance-Specific Guidance:**  
- **Free shipping** is prioritized for first-time orders with store-brand items (`a AND e`) or high-value orders (`d AND (a OR c)`).  
- **Double points** applies to members placing weekend orders (`b AND f`).  
- **CNY 20 off** and **No promotion** are not explicitly triggered in the data but may be covered under the default or other unobserved rules.  

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether `a AND e` or `d AND (a OR c)` takes precedence) could vary.  
- Cases like H13 (where `a AND e` and `d AND (a OR c)` both apply but the answer was incorrect) suggest potential conflicts or missing conditions.  
- **CNY 20 off** was never correctly submitted in the data, so its triggering logic remains unclear.