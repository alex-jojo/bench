

**Skill:**  
When evaluating promotions, the conditions are checked in sequence. The first true condition determines the promotion. The three conditions are:  
1. **a (first order)** → **"Double points"**  
2. **d (subtotal ≥200) OR e (store-brand item)** → **"CNY 20 off"**  
3. **f (Saturday/Sunday)** → **"Free shipping"**  

If none of the conditions are met, the default **"No promotion"** applies.  

**Instance-Specific Guidance:**  
- **Priority Order:** Check `a` first, then `d`/`e`, then `f`.  
- **Conflicts:** If `a` is true, it overrides other conditions. If `d` or `e` is true, it overrides `f`.  
- **Unresolved Alternatives:** The exact condition structure (e.g., combining `b`/`c` with other facts) remains ambiguous, but the above mapping aligns with most sources.  

**Label Mapping:**  
- **"Double points"** if `a` is true.  
- **"CNY 20 off"** if `d` or `e` is true (evaluated after `a`).  
- **"Free shipping"** if `f` is true (evaluated after `d`/`e`).  
- **"No promotion"** if all conditions fail.  

**Note:** This structure ensures all six facts (`a`, `b`, `c`, `d`, `e`, `f`) are used once across the conditions, though `b` and `c` are not explicitly tied to promotions in this mapping. Future cases may require refining this structure.