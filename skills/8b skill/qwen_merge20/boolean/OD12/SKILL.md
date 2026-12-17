

```markdown
## Skill:  
When evaluating promotions, prioritize the following conditions in order:  
1. **First-time order (a)** → **"Double points"**  
2. **Membership (b) or app usage (c)** → **"CNY 20 off"**  
3. **Subtotal ≥ CNY 200 (d), store-brand item (e), or weekend purchase (f)** → **"Free shipping"**  
Default: **"No promotion"** if all conditions are false.  

**Instance-Specific Guidance:**  
- **Condition 1 (a)**: Confirmed by H06, H10, H14, H17 as the trigger for "Double points."  
- **Condition 2 (b/c)**: Validated by H02, H07, H13, H19 for "CNY 20 off."  
- **Condition 3 (d/e/f)**: Supported by H09, H15, H20 for "Free shipping," though H16 shows ambiguity in d's mapping.  
- **Default**: Applies only if all three conditions are false (e.g., H12).  

**Unresolved Alternatives:**  
- **Condition 3's mapping**: Conflicting feedback (H15: d → "Free shipping," H16: d → "CNY 20 off") suggests dependency on condition order or additional rules.  
- **Priority of d vs. e/f**: If d is evaluated before e/f, it may override "Free shipping" logic.  
- **Condition 2's exclusivity**: If both b and c are true, the promotion remains "CNY 20 off" (no conflict).  

**Label Mapping:**  
- **"Double points"**: First-time orders (a).  
- **"CNY 20 off"**: Membership (b) or app usage (c).  
- **"Free shipping"**: Subtotal ≥ CNY 200 (d), store-brand (e), or weekend (f).  
- **"No promotion"**: Default if all conditions fail.  
```