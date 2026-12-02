

# Decision Procedure for Promotion Application

## Ordered Conditions and Default
1. **Condition 1**: If the customer is a **first-time order** (`a = true`) **and** the merchandise subtotal is ≥ CNY 200 (`d = true`), apply **"Double points"**.  
2. **Condition 2**: If the customer is a **Member** (`b = true`) **and** placed the order via the **App** (`c = true`), apply **"CNY 20 off"**.  
3. **Condition 3**: If the order includes a **store-brand item** (`e = true`) **and** was placed on a **weekend** (`f = true`), apply **"Free shipping"**.  
4. **Default**: If none of the above conditions are met, apply **"No promotion"**.  

---

## Key Rules and Precedence
- **Condition 1** takes precedence over Conditions 2 and 3. If `a` and `d` are both true, **"Double points"** is applied regardless of other facts.  
- **Condition 2** applies only if `b` and `c` are true **and** Condition 1 is false.  
- **Condition 3** applies only if `e` and `f` are true **and** Conditions 1 and 2 are false.  
- **Default** is used if all three conditions are false.  

---

## Fact Usage and Conflicts
- **Each fact is used exactly once** across the three conditions:  
  - `a` and `d` in Condition 1.  
  - `b` and `c` in Condition 2.  
  - `e` and `f` in Condition 3.  
- **Conflicts**:  
  - Some sources (e.g., H07, H14) suggest `d` and `e` might trigger **"CNY 20 off"** or **"Free shipping"**, but these combinations are not explicitly included in the conditions due to the **fact usage constraint**.  
  - The promotion for `c` and `d` (e.g., H19) is not explicitly covered, as `c` is already used in Condition 2.  

---

## Instance-Specific Guidance
- **Prioritize Condition 1** (`a` and `d`) first, as it overrides other conditions.  
- **Avoid assuming** that `d` alone or `e` alone triggers promotions unless explicitly defined.  
- **"CNY 20 off"** is tied to **membership and app usage** (`b` and `c`), not to `d` or `e` alone.  
- **"Free shipping"** is tied to **store-brand items and weekends** (`e` and `f`), not to `d` alone.  

---

## Unresolved Alternatives
- The mapping of **`d` and `e`** to promotions (e.g., **"CNY 20 off"** or **"Free shipping"**) is ambiguous due to conflicting sources.  
- The exact order of evaluation for **`e`** and **`f`** versus **`d`** and **`e`** remains unresolved without further data.  

---

## Example Applications
- **Case 1**: `a = true`, `d = true` → **"Double points"** (Condition 1).  
- **Case 2**: `b = true`, `c = true`, `d = false` → **"CNY 20 off"** (Condition 2).  
- **Case 3**: `e = true`, `f = true`, `a = false` → **"Free shipping"** (Condition 3).  
- **Case 4**: `d = true`, `e = true`, `a = false` → **"No promotion"** (Default).  

---

## Final Note
This structure adheres to the **fact usage constraint** and aligns with the majority of observed promotions. Conflicts in overlapping conditions (e.g., `d` and `e`) are resolved by prioritizing the explicitly defined conditions.