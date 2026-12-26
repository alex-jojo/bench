

# Merged Decision Procedure for Promotion Application

## **Ordered Conditions and Labels**
1. **If a (first order) AND b (Member) is true** → Apply **"Double points"**.  
   - *Support*: H11, H19, H18.  
   - *Priority*: Highest. Overrides other conditions (e.g., weekend orders, subtotal ≥ CNY 200).  

2. **If f (Saturday/Sunday) is true** → Apply **"Free shipping"**.  
   - *Support*: H10, H15.  
   - *Priority*: Second. Overrides conditions involving subtotal or store-brand items (e.g., d AND e).  

3. **If d (subtotal ≥ CNY 200) AND e (store-brand item) is true** → Apply **"CNY 20 off"**.  
   - *Support*: H13.  
   - *Conflict Note*: H12/H17 suggest "Free shipping" for d AND e, but H13 (weekday) confirms "CNY 20 off" when f is false.  

## **Default Rule**
- If **all three conditions are false**, apply **"No promotion"**.  
  - *Support*: H04, H09, H18.  

---

## **Instance-Specific Guidance**
1. **Check for a AND b first** (e.g., first-time Member).  
   - If true, apply **"Double points"** immediately.  
2. **Next, check for f** (weekend order).  
   - If true, apply **"Free shipping"**, even if d AND e are true.  
3. **Then, check for d AND e** (subtotal ≥ CNY 200 and store-brand item).  
   - If true, apply **"CNY 20 off"**.  
4. **Otherwise**, default to **"No promotion"**.  

---

## **Unresolved Conflicts**
- **H12/H17 vs. H13**:  
  - d AND e maps to **"Free shipping"** (H12/H17) or **"CNY 20 off"** (H13).  
  - *Resolution*: H13's case (weekday) supports **"CNY 20 off"** when f is false, but H12/H17 may apply if f is false and other factors (e.g., app usage) are untested.  
- **H14**: e alone triggers a promotion (unknown label).  
  - *Action*: If e is true and no other conditions are met, apply **"Free shipping"** (as in H01/H20) or **"CNY 20 off"** (as in H16).  

---

## **Key Exceptions**
- **H16**: b AND e → **"CNY 20 off"** (overrides d AND e if b is true).  
- **H18**: a, b, c → **"Double points"** (overrides c AND e).  
- **H15**: f (weekend) overrides d AND e (even if d AND e are true).  

---

## **Future Testing Recommendations**
- Validate **d AND e** against **"CNY 20 off"** vs. **"Free shipping"** in weekday cases.  
- Confirm if **e alone** triggers **"Free shipping"** (H01/H20) or **"CNY 20 off"** (H16).  
- Test **a, b, c** for **"Double points"** (H18) vs. **a, b** (H11).  

--- 

This structure balances observed patterns and unresolved conflicts while adhering to the shared task constraints.