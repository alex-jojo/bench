

**Decision Policy**  
Evaluate conditions in order. Use the first true condition; if none apply, use the default.  

1. **If the customer is a Member (b) and this is their first order (a)**, apply **"Double points"**.  
2. **If the merchandise subtotal is at least CNY 200 (d) and the order was placed via the app (c)**, apply **"Free shipping"**.  
3. **If the order includes a store-brand item (e) or was placed on Saturday/Sunday (f)**, apply **"CNY 20 off"**.  
4. **Default**: Apply **"No promotion"** if none of the above conditions are met.  

**Rationale**  
- **Condition 1** aligns with OD06-003 and OD06-005, where "Double points" is correct for first-time members, regardless of other factors.  
- **Condition 2** combines app usage (c) and subtotal (d) to prioritize "Free shipping," as seen in OD06-006 (though conflicts arise when c is false but d is true).  
- **Condition 3** uses e or f for "CNY 20 off," reflecting OD06-001’s rule that app-based orders (c) may override this, but e/f are explicitly tied to the label.  
- **Default** covers cases where no conditions apply (e.g., OD06-007’s examples).  

**Uncertainty**  
- **Condition 2** may conflict with OD06-006’s data, where "Free shipping" is correct even when c is false (website) and d is true.  
- **Condition 3** may incorrectly apply "CNY 20 off" in cases where higher-priority conditions (e.g., Condition 1 or 2) are also true.  
- The role of **c** (order channel) remains ambiguous in some cases, requiring further clarification.