

Based on the provided data, the promotions are applied based on the following conditions:

1. **If the order includes a store-brand item (e)** → **"CNY 20 off"**  
2. **If the order is placed on Saturday or Sunday (f)** → **"Free shipping"**  
3. **If the customer is a first-time order (a), a member (b), and placed via the app (c)** → **"Double points"**  
4. **Default**: **"No promotion"**  

### Key Inferences:
- **"CNY 20 off"** is applied when the order includes a store-brand item (e), regardless of other factors.
- **"Free shipping"** is triggered when the order is placed on weekends (Saturday/Sunday, f).
- **"Double points"** is given to first-time orders (a), members (b), and those placed via the app (c).
- If none of the above conditions are met, the default is **"No promotion"**.

### Unresolved Ambiguities:
- **H01** (correct: "CNY 20 off") has no store-brand item (e is false) and is not on a weekend (f is false), but the promotion still applies. This suggests the conditions may prioritize other factors not explicitly covered here.
- **H15** (correct: "Free shipping") is on a weekend (f is true), aligning with the second condition.

### Skill for Future Cases:
```markdown
If the order includes a store-brand item (e), apply "CNY 20 off".  
If the order is placed on Saturday or Sunday (f), apply "Free shipping".  
If the customer is a first-time order (a), a member (b), and placed via the app (c), apply "Double points".  
Otherwise, apply "No promotion".
```