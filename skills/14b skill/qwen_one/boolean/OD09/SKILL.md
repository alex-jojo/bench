

### Skill for Promotion Application

**Rule:**  
The promotion applied is determined by evaluating the following conditions in order. The first true condition dictates the promotion; otherwise, the default is "No promotion".

1. **CNY 20 off** if:  
   - **(b)** Membership status is "Member" **AND**  
   - **(c)** Order placed through the app **AND**  
   - **(d)** Merchandise subtotal ≥ CNY 200.  

2. **CNY 20 off** if:  
   - **(e)** Order includes a store-brand item **AND**  
   - **(f)** Order placed on Saturday or Sunday.  

3. **Double points** if:  
   - **(d)** Merchandise subtotal ≥ CNY 200 **AND**  
   - **(¬e)** No store-brand item in the order.  

**Default:**  
- **No promotion** if none of the above conditions are met.

---

### Supporting Observations:
- **CNY 20 off** is prioritized for members placing app orders with ≥ CNY 200 (e.g., H08, H18).  
- **CNY 20 off** also applies to orders with store-brand items on weekends (e.g., H13, H14, H16).  
- **Double points** is triggered when subtotal ≥ CNY 200 and no store-brand item (e.g., H09, H10, H11, H19).  
- **Unresolved case:** H01 (b, c, d, e, f all true) was incorrectly labeled "CNY 20 off", but the rule would apply condition 1. Feedback may indicate a mislabeling or a missing override.  

**Note:** The rule assumes condition 1 (member + app + subtotal) takes precedence over condition 2 (store-brand + weekend). If conflicting, prioritize condition 1.