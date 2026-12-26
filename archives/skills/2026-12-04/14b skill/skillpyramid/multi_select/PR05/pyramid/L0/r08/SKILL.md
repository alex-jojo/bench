---
name: multi-select-pr05-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules Observed
From the single successful inspection in **trajectory R08** (application P1), the following patterns emerge:

1. **Check C (Direct settlement documents)** applies when **settlement_channel is "direct"**.  
   - Observed in R08: `settlement_channel: "direct"` → Check C was inspected and found consistent.  
   - **Untested possibility**: If `settlement_channel` were "platform", Check C would be inapplicable.  

2. **Check E (Data processing terms)** applies when **data_access is "personal"**.  
   - Observed in R08: `data_access: "personal"` → Check E was inspected and found consistent.  
   - **Untested possibility**: If `data_access` were "none" or "anonymous", Check E might be inapplicable.  

3. **Checks A (Entity identity) and B (Account ownership)** were applied in R08, but their conditions are **unresolved**.  
   - No explicit attribute dependencies are observed in this example.  
   - **Untested possibility**: These checks may be required for all applications or depend on other attributes (e.g., `supplier_tier`).  

4. **Checks D (Platform payment authorization) and F (Onsite staff credentials)** were **not inspected** in R08.  
   - **Check D** is likely inapplicable when `settlement_channel` is "direct" (as in R08).  
   - **Check F** is likely inapplicable when `onsite_service` is false (as in R08).  

---

#### Procedure for Applying Rules
1. **Inspect checks based on observed attributes**:  
   - If `settlement_channel: "direct"`, inspect **Check C**.  
   - If `data_access: "personal"`, inspect **Check E**.  
   - For **Checks A, B, D, F**, additional data is needed to determine applicability.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C and E in R08).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Handle unresolved cases**:  
   - Do not assume applicability for untested checks (e.g., D or F).  
   - Use the 12-call budget to inspect ambiguous checks if new attributes suggest relevance.  

---

#### Notes
- **No always/never rules** are established from this single trajectory.  
- **Check C and E** are provisionally tied to `settlement_channel` and `data_access`, respectively.  
- **Checks A and B** require further observations to determine their conditions.  
- **Unresolved cases** (e.g., D and F) should be prioritized in future inspections if attributes change.  

Cite: Trajectory R08 (steps 1–5) for observed conditions.
