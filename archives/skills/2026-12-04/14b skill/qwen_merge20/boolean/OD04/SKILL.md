

# Merged Decision Procedure for Promotion Application

## **Ordered Conditions & Labels**
1. **Condition 1**: If **a (first order)** AND **e (store-brand item)** → Apply **"Double points"**  
   *(Supported by H01, H03, H06, H13, H19)*  
2. **Condition 2**: If **d (subtotal ≥ CNY 200)** AND **e (store-brand item)** → Apply **"Double points"**  
   *(Supported by H04, H14)*  
   *OR*  
   If **d (subtotal ≥ CNY 200)** → Apply **"Free shipping"**  
   *(Supported by H07, H12)*  
3. **Condition 3**: If **c (app)** AND **f (weekend)** → Apply **"Free shipping"**  
   *(Supported by H20)*  
   *OR*  
   If **b (member)** AND **e (store-brand item)** → Apply **"Double points"**  
   *(Supported by H08, H19)*  

## **Default**  
If none of the above conditions are true → Apply **"No promotion"**  

---

## **Unresolved Conflicts & Alternatives**
- **Condition Order**: The exact priority of conditions (e.g., whether "d" alone overrides "a AND e") is unclear. H07 suggests **d** triggers **"Free shipping"** first, while H01/H03 prioritize **a AND e** for **"Double points"**.
- **Condition Groupings**: Multiple fact combinations map to the same label (e.g., **a AND e**, **b AND e**, **d AND e** all trigger **"Double points"**), but the task states each fact is used *exactly once* across the three conditions.
- **Ambiguous Triggers**: Conditions like **c AND f** (app + weekend) for **"Free shipping"** (H20) vs. **d** alone for **"Free shipping"** (H07) may conflict if both are true.

---

## **Instance-Specific Guidance**
1. **Prioritize "Double points"** when:  
   - **a (first order)** AND **e (store-brand item)** are true (H01, H03, H13).  
   - **b (member)** AND **e (store-brand item)** are true (H08, H19).  
   - **d (subtotal ≥ 200)** AND **e (store-brand item)** are true (H04, H14).  

2. **Prioritize "Free shipping"** when:  
   - **d (subtotal ≥ 200)** is true (H07, H12).  
   - **c (app)** AND **f (weekend)** are true (H20).  

3. **Default to "No promotion"** if:  
   - **a (first order)** is false (e.g., H05, H17).  
   - **b (member)** is false (e.g., H05, H17).  
   - All conditions fail (H16, H18).  

---

## **Key Exceptions & Notes**
- **"Double points"** overrides **"Free shipping"** if **a AND e** or **b AND e** are true (H01, H09, H19).  
- **"CNY 20 off"** is not explicitly tied to any condition in the resolved data.  
- **Weekend orders (f)** may trigger **"Free shipping"** (H12, H20) or **"Double points"** (H09, H11) depending on other facts.  

---

## **Future Testing Recommendations**
- Validate whether **d** alone (subtotal ≥ 200) takes precedence over **a AND e**.  
- Confirm if **c AND f** (app + weekend) maps to **"Free shipping"** or **"Double points"** in cases where **d** is also true.  
- Determine if **b (member)** alone or **a (first order)** alone can trigger promotions without requiring **e** or **d** (H06, H08).