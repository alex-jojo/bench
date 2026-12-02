

The promotion rules are determined by evaluating three conditions in order, with the first true condition applying. The conditions and their corresponding promotions are as follows:

1. **If the order is a first order (a)** → **CNY 20 off**  
   - This applies when the customer has no prior completed orders.  
   - Example: H02 (first order, store-brand item) correctly triggers "CNY 20 off".

2. **If the customer is a member (b) and the order is placed through the app (c)** → **Double points**  
   - This applies to members who use the app.  
   - Example: H04 (member, app, store-brand) correctly triggers "Double points".

3. **If the order is on a weekend (f) and includes a store-brand item (e)** → **CNY 20 off**  
   - This applies to weekend orders with store-brand items.  
   - Example: H02 (Saturday, store-brand) correctly triggers "CNY 20 off".

**Default**: **No promotion** (applies if none of the above conditions are met).

### Key Observations:
- **CNY 20 off** is prioritized for first orders (a) and weekend store-brand orders (f and e).  
- **Double points** are prioritized for members using the app (b and c).  
- **No promotion** is the fallback when none of the conditions are met.  

### Unresolved Alternatives:
- The condition for **CNY 20 off** on weekends (f and e) may overlap with first-order promotions (a), but the order of evaluation ensures the first condition (a) takes precedence.  
- Cases like H05 (d true, e false) suggest that the rules may have exceptions or additional conditions not explicitly covered by the three stated rules.  

This structure aligns with the feedback from the examples, ensuring correct promotions are applied based on the priority of conditions.