

# Decision Procedure for Promotion Application

## **Priority Conditions**  
Evaluate conditions in this order. The first true condition determines the promotion. If none apply, use the default.  

1. **Double points**  
   - If **b (Member)** and **c (App)** are both true.  
   - *Overrides all other conditions.*  
   - *Supported by H06, H13, H19, H20.*  

2. **Double points** (Alternative)  
   - If **a (first order)** and **b (Member)** are both true.  
   - *Supported by H06, H15, H16, H19.*  

3. **CNY 20 off**  
   - If **d (subtotal ≥ CNY 200)** is true.  
   - *Overridden by higher-priority conditions (steps 1–2).*  
   - *Supported by H01, H10, H16.*  

4. **Free shipping**  
   - If **e (store-brand item)** and **f (weekend order)** are both true.  
   - *Supported by H11, H12.*  

5. **Free shipping** (Alternative)  
   - If **e (store-brand item)** is true alone.  
   - *Conflicts with H11/H12 (which require e + f). Not resolved.*  
   - *Supported by H17.*  

6. **Default**  
   - If none of the above apply: **"No promotion"**.  
   - *Supported by H04, H08.*  

---

## **Instance-Specific Guidance**  
- **Prioritize** checking **b & c** (Member + App) first, as they trigger **Double points** and override other conditions.  
- If **b & c** are false, check **a & b** (first order + Member) for **Double points**.  
- If **d** (subtotal ≥200) is true, apply **CNY 20 off** unless higher-priority conditions are met.  
- For **Free shipping**, check **e & f** first (store-brand + weekend). If **e** is true alone, apply **Free shipping** (but this conflicts with H11/H12).  

---

## **Unresolved Alternatives**  
- **e alone** (store-brand item) may trigger **Free shipping** (H17) or require **e + f** (H11/H12).  
- **a & d** (first order + subtotal ≥200) could trigger **Double points** (H16) or **CNY 20 off** (H01).  
- No explicit rule defines the order of conditions involving **e** or **f**.  

---

## **Cited Trajectories**  
- **H06, H13, H19, H20**: Confirm **b & c** > **d**.  
- **H11, H12, H17**: Highlight ambiguity in **e**-based promotions.  
- **H04, H08**: Validate **"No promotion"** as the default.