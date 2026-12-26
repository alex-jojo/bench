

The promotion applied depends on the order's attributes, evaluated in sequence. The three conditions are:

1. **CNY 20 off**: If the order has a store-brand item (e), a subtotal ≥ CNY 200 (d), and the customer is a member (b).  
2. **Free shipping**: If the order is placed on Saturday or Sunday (f).  
3. **Double points**: If the order is placed through the app (c) and the customer is a member (b).  

**Default**: "No promotion" if none of the above apply.  

### Skill Induction
**Skill**:  
- **CNY 20 off** applies when the order includes a store-brand item, has a subtotal ≥ CNY 200, and the customer is a member.  
- **Free shipping** applies if the order is placed on Saturday or Sunday.  
- **Double points** applies if the order is placed through the app and the customer is a member.  
- **No promotion** is the default if none of the above conditions are met.  

**Instance-Specific Guidance**:  
- **CNY 20 off** is prioritized over **Double points** if both conditions are met (e.g., store-brand item + app order + member status).  
- **Free shipping** takes precedence over **Double points** if both apply (e.g., Saturday order + app order + member status).  
- **Double points** is only valid when the app is used and the customer is a member, not when the order is placed on weekends.  

**Unresolved Alternatives**:  
- Conflicts arise when the app is used on weekends (e.g., H11), where **Double points** is correct but **Free shipping** would also apply. This suggests the conditions may need refinement, but the current mapping aligns with most cases.