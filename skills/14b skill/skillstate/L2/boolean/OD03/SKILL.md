

**Decision Policy:**

1. **If the merchandise subtotal is at least CNY 200 (d) AND the order includes a store-brand item (e)**, apply **"CNY 20 off"**.  
2. **If the order was placed via the app (c) AND on a weekend (f)**, apply **"Free shipping"**.  
3. **If the customer is a first-time order (a) AND is a member (b)**, apply **"Double points"**.  
4. **Default**: Apply **"No promotion"** if none of the above conditions are met.  

---

**Rationale:**  
- **Condition 1 (d AND e → "CNY 20 off")**: Supported by OD03-002 (correct label "CNY 20 off" when d and e were true, and "Double points" was incorrectly submitted).  
- **Condition 2 (c AND f → "Free shipping")**: Confirmed by OD03-003 (app + weekend triggered "Free shipping" when subtotal was ≥200, but "Free shipping" was incorrect when order channel was Website).  
- **Condition 3 (a AND b → "Double points")**: Validated by OD03-006 (first-time member + app + store-brand item + weekend triggered "Double points").  
- **Default**: Ensures all six facts are used exactly once across conditions (d, e, c, f, a, b).  

**Uncertainty:**  
- Conflicts arise in cases where multiple conditions overlap (e.g., OD03-005: a AND b → "Double points" contradicts "CNY 20 off" when d is false).  
- No clear priority for overlapping conditions (e.g., whether "CNY 20 off" or "Double points" takes precedence when both d AND e and a AND b are true).  
- The policy assumes no additional interactions between facts beyond those explicitly stated.