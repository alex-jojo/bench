

```markdown
## Skill: Promotion Decision Procedure

**Condition Order & Promotion Mapping**  
1. **First Order (a)**: If true → **"Double points"**  
2. **App (c) AND Subtotal ≥ CNY 200 (d)**: If true → **"CNY 20 off"**  
3. **Store-Brand Item (e)**: If true → **"Double points"**  
4. **Saturday (f)**: If true → **"Free shipping"**  
5. **Default**: **"No promotion"** (if all conditions fail)  

**Instance-Specific Guidance**  
- **Priority**: `a` (first order) > `c AND d` > `e` > `f`.  
- **Conflicts**:  
  - If `e` is true but `a` or `c AND d` are also true, the earlier condition (e.g., `a`) overrides.  
  - `e` and `f` may conflict if both are true, but the order of evaluation determines the result.  
  - `c AND d` directly maps to **"CNY 20 off"**; `e` and `a` map to **"Double points"**.  

**Unresolved Alternatives**  
- If `e` is evaluated before `c AND d`, it might trigger **"Double points"** instead of **"CNY 20 off"**.  
- If `f` is prioritized over `e`, **"Free shipping"** could apply.  
- The exact condition order for `e` vs. `f` remains ambiguous.  

**Label**: "Double points" (if `a` or `e` is the first true condition)  
```