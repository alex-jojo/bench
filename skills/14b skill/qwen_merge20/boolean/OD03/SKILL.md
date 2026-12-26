

# Merged Decision Procedure for Promotion Application

## Ordered Conditions

1. **If** the order is placed via the app (`c = true`) **AND** the merchandise subtotal is ≥ CNY 200 (`d = true`), apply **"Free shipping"**.  
   *(Supported by H04, H08, H15, H19; overrides other conditions like "Double points" or "CNY 20 off")*

2. **If** the customer is a **Member** (`b = true`) **AND** the order was placed on a **weekend** (`f = true`), apply **"Free shipping"**.  
   *(Supported by H02, H11; overrides conditions like "Double points" if unmet)*

3. **If** the customer is a **first-time orderer** (`a = true`), **Member** (`b = true`), and placed the order via the app (`c = true`), apply **"Double points"**.  
   *(Supported by H01; prioritized over other promotions like "CNY 20 off" if all three facts are true)*

## Default  
If none of the above conditions apply, use **"No promotion"**.

---

## Unresolved Conflicts and Guidance

### Conflicts
- **"CNY 20 off"** is ambiguously tied to conditions like `e OR f` (H10) or `b AND c` (H12), but these are not explicitly ordered relative to the three main conditions above.
- **"Double points"** may also apply via `a AND e` (H05, H14) or `a AND f` (H09), but these are not included in the ordered conditions and would fall under the default unless explicitly prioritized.
- **"Free shipping"** is triggered by multiple combinations (e.g., `d AND e`, `c AND e`, `f alone`), but the first two conditions above take precedence.

### Guidance for Future Cases
- **Prioritize** checking for `c AND d` (app + subtotal ≥200) first, as it overrides other promotions.
- If `c AND d` is false, check for `b AND f` (member + weekend) next.
- If both are false, check for `a AND b AND c` (first order + member + app) for "Double points".
- **Avoid assuming** promotions like "CNY 20 off" or "Double points" unless the specific conditions (`e OR f`, `a AND e`, etc.) are explicitly true and not overridden by higher-priority rules.
- **Unresolved Alternatives**: The role of `e` (store-brand item) and `f` (weekend) in combinations like `e AND f` (H20) or `e OR f` (H10) remains ambiguous and may require further testing.