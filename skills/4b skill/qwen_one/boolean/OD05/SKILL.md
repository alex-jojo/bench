

The store applies promotions based on the following conditions, evaluated in order:

1. **If the order was placed on Saturday or Sunday (f)** → **Free shipping**.  
2. **If the customer is a Member (b) and the subtotal is ≥ CNY 200 (d)** → **CNY 20 off**.  
3. **If the order was placed through the app (c)** → **Double points**.  
4. **Default** → **No promotion**.  

### Key Inferences:
- **Free shipping** is applied when the order is placed on weekends (Saturday/Sunday).  
- **CNY 20 off** is applied to Member orders with a subtotal ≥ CNY 200, regardless of the day.  
- **Double points** is applied to orders placed via the app, even if the subtotal is below CNY 200.  
- If none of the above conditions are met, **No promotion** is the default.  

### Unresolved Alternative:
The promotion for H17 (a Member, subtotal ≥ CNY 200, but not on weekends) was incorrectly labeled as "CNY 20 off" by the system, suggesting a possible exception or error in the rule application. However, the majority of cases align with the above conditions.  

### Skill for Future Cases:
```markdown
If the order was placed on Saturday or Sunday → Free shipping.  
Else if the customer is a Member and the subtotal is ≥ CNY 200 → CNY 20 off.  
Else if the order was placed through the app → Double points.  
Else → No promotion.
```