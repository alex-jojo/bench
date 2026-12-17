

The promotion applied depends on the following conditions evaluated in order:  
1. **First order (a)** → "CNY 20 off"  
2. **Store-brand item (e)** → "CNY 20 off"  
3. **Saturday order (f)** → "CNY 20 off"  
**Default**: "No promotion"  

**Double points** applies if the customer is a member (b) and the subtotal ≥ CNY 200 (d).  
**Free shipping** applies if the order is via app (c) and subtotal ≥ CNY 200 (d).  

**Unresolved alternatives**:  
- Conflicts arise when conditions overlap (e.g., H03: store-brand and Saturday trigger "CNY 20 off" but feedback says incorrect).  
- H05 and H17 show "CNY 20 off" with subtotal ≥200 (d) without store-brand or Saturday, suggesting d might be a standalone condition.  

**Instance-specific guidance**:  
- Prioritize a, e, f for "CNY 20 off".  
- Use b AND d for "Double points", c AND d for "Free shipping".  
- Default to "No promotion" if none of the above apply.  

**Skill**:  
Evaluate conditions in order: first order (a), store-brand (e), Saturday (f). Apply "CNY 20 off" if any are true. Otherwise, check b AND d (Double points), c AND d (Free shipping), or default to "No promotion". Unresolved cases may require additional constraints (e.g., excluding members with d ≥200).