

**Decision Policy**  
- **Condition 1 (highest priority):** If **(b AND c)** → **"Double points"**  
- **Condition 2:** If **(d AND e)** → **"CNY 20 off"**  
- **Condition 3:** If **(a AND f)** → **"Free shipping"**  
- **Default:** **"No promotion"** (applies only if all three conditions are false).  

**Rationale**  
1. **Condition 1** uses **b** (Membership) and **c** (App order) to prioritize **"Double points"** for members using the app, aligning with confirmed cases (e.g., OD05-001, OD05-006).  
2. **Condition 2** uses **d** (≥ CNY 200 subtotal) and **e** (store-brand item) to apply **"CNY 20 off"**, supported by OD05-005’s confirmed correct label.  
3. **Condition 3** uses **a** (first-time order) and **f** (weekend order) for **"Free shipping"**, matching OD05-007’s correct label.  
4. **Default** applies when none of the above conditions are met (e.g., OD05-008’s input with **a, b, c** false).  

**Fact Usage**  
- **a**: Condition 3  
- **b**: Condition 1  
- **c**: Condition 1  
- **d**: Condition 2  
- **e**: Condition 2  
- **f**: Condition 3  

**Uncertainty**  
- Overlapping scenarios (e.g., **d AND e AND a AND f**) are resolved by prioritizing Condition 1 → 2 → 3.  
- Limited data on edge cases (e.g., **d AND f** without **a** or **e**) may require further validation.