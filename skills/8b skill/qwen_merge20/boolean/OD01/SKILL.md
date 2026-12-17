

**Skill:**  
When evaluating promotions, check the following conditions in order:  
1. **First-time order (a)** → "Double points".  
2. **Subtotal ≥ CNY 200 (d)** → "CNY 20 off".  
3. **Saturday (f)** → "Free shipping".  
Default: "No promotion".  

**Instance-Specific Guidance:**  
- **Priority of conditions**: The order of evaluation is critical. For example, if a (first order) is true, it overrides other conditions (e.g., d or f).  
- **Unresolved Conflicts**:  
  - **Store-brand items (e)** or **membership (b)** may trigger "Double points" if included in earlier conditions, but their exact mapping remains unresolved.  
  - **App usage (c)** paired with d (subtotal ≥200) triggers "CNY 20 off" in some cases (e.g., H13), but this depends on condition structure.  
- **Key Mappings**:  
  - **a (first order)** → "Double points" (confirmed in H03, H07, H09, H11).  
  - **d (subtotal ≥200)** → "CNY 20 off" (confirmed in H05, H13, H17).  
  - **f (Saturday)** → "Free shipping" (confirmed in H12, H18).  
- **Default**: "No promotion" applies only if all conditions are false (e.g., H06).  

**Unresolved Alternatives**:  
- **Condition order ambiguity**: If e (store-brand) or b (membership) are evaluated before d or f, they may trigger "Double points" or other promotions.  
- **App usage (c)**: While c alone does not trigger a promotion, it may interact with d (e.g., c AND d → "CNY 20 off").  

**Example**:  
- If a (first order) is true, "Double points" applies regardless of other facts.  
- If a is false but d is true, "CNY 20 off" applies.  
- If a and d are false but f is true, "Free shipping" applies.  
- If all conditions are false, "No promotion" is default.  

**Note**: This skill assumes the condition order prioritizes a, d, and f. Adjustments may be needed if other conditions (e.g., b, c, e) are prioritized in different scenarios.