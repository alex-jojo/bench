

```markdown
## Skill for Promotion Decision

### Rule Prioritization
1. **CNY 20 off** applies if the order is placed via the app (c) **and** includes a store-brand item (e).  
   - *Evidence*: H01, H05, H10.  
   - *Unresolved*: Could `e` alone trigger this promotion if `c` is not required?  

2. **Free shipping** applies if:  
   - The merchandise subtotal is ≥ CNY 200 (d), **or**  
   - The order is placed on a weekend (f).  
   - *Evidence*: H03, H19, H06.  
   - *Unresolved*: Could `e` (store-brand item) also trigger this?  

3. **Double points** applies if:  
   - The order is the customer's first order (a), **or**  
   - The customer is a member (b).  
   - *Evidence*: H09, H20, H15.  
   - *Unresolved*: Could `b` and `f` (weekend) override this?  

4. **No promotion** applies if all three conditions are false.  

### Condition Order (Based on Evidence)  
- **First**: Check `c AND e` (CNY 20 off).  
- **Second**: Check `d OR f` (Free shipping).  
- **Third**: Check `a OR b` (Double points).  
- **Default**: No promotion.  

### Conflicts & Unresolved Alternatives  
- **`e` alone**: Could trigger "Free shipping" (H19) or "CNY 20 off" (H04), depending on condition order.  
- **`d` vs. `f`**: Both map to "Free shipping," but the priority between them is unclear.  
- **`b` vs. `f`**: H18 suggests `b` (membership) might override `f` (weekend) in some cases.  

### Instance-Specific Guidance  
- Prioritize `c AND e` for "CNY 20 off" if both are true.  
- If `d` or `f` is true, apply "Free shipping" unless overridden by a higher-priority condition.  
- If `a` or `b` is true, apply "Double points" unless overridden.  
- If all conditions fail, default to "No promotion."  

### Example Application  
- **Order**: `c = true`, `e = true`, `d = false`, `f = false` → **"CNY 20 off"** (via `c AND e`).  
- **Order**: `d = true`, `e = false`, `f = false` → **"Free shipping"** (via `d`).  
- **Order**: `a = true`, `b = false`, `c = false` → **"Double points"** (via `a`).  
- **Order**: `a = false`, `b = false`, `c = false`, `d = false`, `e = false`, `f = false` → **"No promotion"**.  
```