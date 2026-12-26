

# Final Skill for Instance H01-H20

## **Ordered Conditions & Promotions**
1. **`a AND b`** → **"Double points"**  
   - *Supported by H06, H19, H20* (first-time member triggers "Double points").  
   - *Conflict note*: H01 (a&b true) incorrectly applied "CNY 20 off" instead of "Double points" (unresolved).  

2. **`d AND e`** → **"CNY 20 off"**  
   - *Supported by H14, H18* (subtotal ≥200 + store-brand item).  
   - *Conflict note*: H01 (d&e true) applied "CNY 20 off" (matches), but H16 (a&d true) applied "Double points" (unresolved).  

3. **`c AND f`** → **"Free shipping"**  
   - *Supported by H02, H12, H13* (app + weekend order).  

## **Default**
- If none of the above conditions are met: **"No promotion"**.  

---

## **Instance-Specific Guidance**  
- **Priority Order**: Check conditions in the listed order (1 → 2 → 3).  
- **Unresolved Conflicts**:  
  - **`a AND b`** vs. **`a AND d`** both trigger "Double points" in some cases (H06, H16) but are not explicitly ordered.  
  - **`d AND e`** maps to "CNY 20 off" (H14, H18) but may conflict with "Double points" in H16 (a&d true).  
- **Default Rule**: Apply "No promotion" only if all three conditions are false (e.g., H08, H11).  

---

## **Example Decision Flow**  
1. **Check `a AND b`**:  
   - If true → **"Double points"** (H06, H19).  
   - If false → Continue.  

2. **Check `d AND e`**:  
   - If true → **"CNY 20 off"** (H14, H18).  
   - If false → Continue.  

3. **Check `c AND f`**:  
   - If true → **"Free shipping"** (H02, H12).  
   - If false → **"No promotion"**.  

---

## **Key Notes**  
- **Conflict Resolution**: If multiple conditions are true (e.g., `a AND b` and `d AND e`), apply the **first true condition** in the ordered list.  
- **Unresolved Mappings**:  
  - **`a AND d`** (first order + subtotal ≥200) may also trigger "Double points" (H16), but this is not explicitly ordered.  
  - **`b AND c`** (member + app) triggers "Double points" (H20), but its priority is unclear.  

**Cited Trajectories**: H01–H20.