

```markdown
## Skill: Promotion Decision Procedure

### Condition Order and Mapping
1. **First Condition**: `(a AND c)` → "Double points"  
   - Triggers if the order is the customer's first order (`a = true`) **and** placed via the app (`c = true`).  
   - Overrides all other conditions if true.  

2. **Second Condition**: `(d OR e)` → "CNY 20 off" or "Free shipping"  
   - If **`d` (subtotal ≥ CNY 200)** is true → "CNY 20 off".  
   - If **`e` (store-brand item)** is true → "Free shipping".  
   - Prioritizes `d` over `e` if both are true.  

3. **Third Condition**: `f` (Saturday/Sunday) → "Free shipping"  
   - Applies only if the order is placed on a weekend (`f = true`) **and** the first two conditions are false.  

### Default: "No promotion"  
- Applies if all three conditions are false.  

---

### Guidance for Evaluation
- **Prioritize `a` (first order) and `c` (app)** first. If both are true, "Double points" applies immediately.  
- If `a` or `c` are false, evaluate `(d OR e)` next.  
  - Use `d` (subtotal ≥ 200) to trigger "CNY 20 off" if true.  
  - Use `e` (store-brand item) to trigger "Free shipping" if `d` is false.  
- If neither `d` nor `e` is true, check `f` (weekend) for "Free shipping".  
- If all conditions fail, default to "No promotion".  

---

### Unresolved Conflicts
- **Condition Order Ambiguity**:  
  - If `d` and `e` are both true, the promotion depends on whether `d` is prioritized over `e` in the second condition.  
  - If `f` is true but the first two conditions are false, "Free shipping" applies, but this may conflict with `e`-triggered promotions.  
- **Fact Usage**:  
  - Some sources imply `b` (membership) or `a` (first order) are not part of the conditions, while others use them. The exact mapping remains instance-specific.  

---

### Example Scenarios
1. **First Order via App** (`a = true`, `c = true`) → **"Double points"**  
2. **Subtotal ≥ 200** (`d = true`) → **"CNY 20 off"** (if first two conditions fail).  
3. **Weekend Order** (`f = true`) → **"Free shipping"** (if first two conditions fail).  
4. **No Valid Conditions** → **"No promotion"**.  

This structure ensures precedence for first-time app users, prioritizes subtotal-based discounts, and defaults to no promotion when none of the criteria are met.
```