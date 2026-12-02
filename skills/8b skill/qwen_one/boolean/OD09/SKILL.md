

Based on the historical submissions and feedback, the promotion rules can be inferred as follows:

**Skill:**  
Prioritize promotions based on the order day (Saturday/Sunday) first. If not applicable, check for store-brand items with a subtotal ≥ CNY 200. If neither, check if the order was placed via app with a subtotal ≥ CNY 200. Default to "No promotion" if none of the conditions are met.  

**Unresolved Alternatives:**  
- Cases where the subtotal ≥ CNY 200 but no store-brand item or app placement (e.g., H19) may require additional conditions not explicitly captured in the data.  
- Conflicts arise when multiple conditions overlap (e.g., Saturday + store-brand item).  

**Instance-Specific Guidance:**  
- **CNY 20 off** applies to Saturday/Sunday orders (f = true).  
- **Double points** applies to orders with subtotal ≥ CNY 200 and either store-brand items (e = true) or app placement (c = true).  
- **No promotion** is the default when none of the above conditions are met.  

**Supporting Trajectories:**  
- H08, H13, H14, H16, H18 (CNY 20 off via Saturday).  
- H06, H09, H10, H11, H19 (Double points via subtotal ≥ 200 + store-brand/app).  
- H04, H05, H17 (No promotion for non-matching conditions).