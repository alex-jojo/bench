

Based on the analysis of the provided cases, the promotions are applied based on the following conditions:

1. **Double points** applies if the customer is a **Member** (b), placed the order via the **App** (c), has a **subtotal ≥ CNY 200** (d), and includes a **store-brand item** (e).  
2. **CNY 20 off** applies if the order is placed on **Saturday/Sunday** (f), has a **subtotal ≥ CNY 200** (d), and includes a **store-brand item** (e).  
3. **Free shipping** applies if the customer is a **first-time order** (a), has a **subtotal ≥ CNY 200** (d), and includes a **store-brand item** (e).  
4. If none of the above conditions are met, the default promotion is **No promotion**.

### Skill:  
**Promotion Logic**  
- **Double points**: (b and c and d and e)  
- **CNY 20 off**: (f and d and e)  
- **Free shipping**: (a and d and e)  
- **Default**: "No promotion"  

**Key Observations**:  
- **CNY 20 off** is applied when the order is on weekends (f) and includes a store-brand item (e) with a subtotal ≥ CNY 200 (d), regardless of membership or order channel.  
- **Double points** require membership (b), app usage (c), and store-brand items (e) with a subtotal ≥ CNY 200 (d).  
- **Free shipping** is only applicable for first-time orders (a) with store-brand items (e) and a subtotal ≥ CNY 200 (d).  
- **No promotion** is the default when none of the conditions are met.  

**Unresolved Alternative**:  
The condition for **CNY 20 off** may occasionally conflict with other promotions (e.g., H07), but the feedback consistently validates the default in such cases. This suggests the conditions are prioritized in the order listed.