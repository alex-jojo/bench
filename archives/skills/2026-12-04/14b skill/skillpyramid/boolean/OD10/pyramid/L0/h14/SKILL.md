---
name: OD-od10-h14
description: |
  **Provisional Skill for Instance H14**
---

**Provisional Skill for Instance H14**  
- **Observed Facts**: `a` (first order), `c` (app), `d` (subtotal ≥200), `e` (store-brand item), `f` (weekend).  
- **Conditions Evaluated**:  
  - **Condition 1**: `a AND c AND d` → Likely triggers **"Double points"** (since all three are true).  
  - **Condition 2**: `e AND f` → Could trigger **"Free shipping"** (both true).  
  - **Condition 3**: `b` (membership is "Member") → False (membership is "Regular customer").  
- **Default**: **"No promotion"**.  
- **Correct Label**: **"Double points"** (Condition 1 applies first).  
- **Why "CNY 20 off" is incorrect**: The submitted label likely assumed Condition 2 or 3, but Condition 1 takes precedence.  
- **Unresolved**: The exact mapping of conditions to labels is not fully confirmed, but `a AND c AND d` strongly supports "Double points."  

**Instance-Specific Guidance**: Prioritize `a`, `c`, and `d` for "Double points." Avoid assuming "CNY 20 off" without verifying membership status (`b`).
