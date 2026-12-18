

```markdown
**Skill:**  
When evaluating promotions, prioritize the following conditions in order:  
1. **First Order (a)**: If the customer's first order (a) is true, apply **"Double points"**.  
2. **Store-Brand Item (e)**: If the order includes a store-brand item (e) and this condition is evaluated before others, apply **"Double points"**.  
3. **App + Subtotal ≥200 (c AND d)**: If the order is placed via the app (c) and the subtotal meets the threshold (d), apply **"CNY 20 off"**.  
4. **Saturday (f)**: If the order is placed on Saturday (f) and this condition is evaluated before others, apply **"Free shipping"**.  
5. **Default**: If none of the above conditions are true, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Confirmed**: Conditions involving a (first order) or e (store-brand) prioritize **"Double points"**. Conditions involving c AND d prioritize **"CNY 20 off"**, and f (Saturday) prioritizes **"Free shipping"**.  
- **Unresolved Conflicts**:  
  - The exact order of conditions (e.g., e vs. f, c AND d vs. a) determines the correct promotion. For example, if e is evaluated before f, "Double points" overrides "Free shipping" even if f is true.  
  - Some sources suggest that a (first order) triggers "Double points" regardless of other conditions, while others imply that e or c AND d might override it if evaluated first.  
- **Key Rule**: The first true condition in the evaluation order determines the promotion. Feedback rules out incorrect labels (e.g., "CNY 20 off" being invalid in H01) but does not resolve all condition priorities.  
```