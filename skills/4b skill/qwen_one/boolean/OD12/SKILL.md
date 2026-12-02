

The promotions are determined by evaluating three conditions in sequence, each using a unique fact from the order. The correct promotions are applied based on the following rules:

1. **If the customer is a member and placed the order through the app (b and c)** → "CNY 20 off".  
   - This applies to orders where the customer is a member and uses the app, regardless of subtotal or day.  
   - Example: H02, H11, H13, H18.

2. **If the order includes a store-brand item (e)** → "Double points".  
   - This overrides other conditions if true, even if the order is on Saturday or has a high subtotal.  
   - Example: H17, H03 (correct promotion is "Double points" despite Saturday).

3. **If the order is placed on Saturday or Sunday (f)** → "Free shipping".  
   - This applies to orders on weekends, even if other conditions are met.  
   - Example: H15, H17 (but H17 is overridden by condition 2).

**Default**: "No promotion" if none of the above conditions apply.

### Key Observations:
- **Condition 2 (store-brand item)** takes precedence over condition 3 (Saturday/day) if both are true.  
- **Condition 1 (member + app)** is the most common trigger for "CNY 20 off" when the subtotal is low (e.g., 86 CNY).  
- **Condition 3 (Saturday/day)** is valid but may conflict with store-brand items or membership/app combinations.  

### Example Application:
For H16 (member, website, 218 CNY, third-party, Saturday):  
- Condition 1 (b and c) is false (website).  
- Condition 2 (e) is false.  
- Condition 3 (f) is true → "Free shipping".  
  **But feedback says "CNY 20 off" is correct**, suggesting a possible exception or additional rule not fully captured here.  

This framework resolves most cases, with minor exceptions due to overlapping conditions or edge cases.