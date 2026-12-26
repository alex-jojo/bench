---
name: multi-select-pr06-r14
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory R14**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R14, the application had `settlement_channel: direct`, and the first inspection of Check C returned **reward 1** (indicating applicability). No other attributes (e.g., `data_access`, `supplier_tier`) were linked to this check in this case.  
   - **Unresolved**: Whether other attributes (e.g., `settlement_region`) influence this check’s applicability is untested.

2. **Checks A (Entity identity) and B (Account ownership)**  
   - **Observed applicability**: Both checks were applied in R14 and returned **reward 1**, but no attributes were explicitly tied to their applicability in this case.  
   - **Unresolved**: The policy for these checks is unclear. They may be **always required** (e.g., universal identity/ownership verification), but this cannot be confirmed with the current data. Alternative explanations (e.g., dependency on `data_access` or `supplier_tier`) are preserved.

3. **Checks D (Platform payment authorization), E (Data processing terms), F (Onsite staff credentials)**  
   - **No evidence of applicability** in R14.  
   - **Unresolved**:  
     - Check D may apply when `settlement_channel` is **platform** (opposite of C).  
     - Check E might depend on `data_access: personal` (untested here).  
     - Check F may apply when `onsite_service: true` (untested in this case, as the check was not inspected).

---

#### **Procedure for Applying Rules**
1. **Inspect Check C** if `settlement_channel` is **direct**.  
   - Use `inspect(application_id, "C")` to verify documents.  
   - Include in the report if `finding` is **consistent** or **defective** (material defects still require reporting).  

2. **Inspect Checks A and B** unconditionally (based on R14’s observed applicability).  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")`.  
   - Include in the report if findings are **consistent** or **defective**.  

3. **Inspect other checks (D, E, F)** only if their attributes match hypothesized conditions (e.g., `settlement_channel: platform`, `data_access: personal`, `onsite_service: true`).  
   - These conditions are **unconfirmed** and require further testing.  

4. **Submit Report**  
   - Include all applicable checks (A, B, C) with their findings and evidence IDs.  
   - Use `submit_report(application_id, report)` with `decision: approve` if all findings are **consistent**; otherwise, `decision: request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency is confirmed. Could be universal or conditional on untested attributes.  
- **Checks D, E, F**: No evidence of applicability in R14. Hypotheses (e.g., `settlement_channel`, `data_access`, `onsite_service`) are speculative.  
- **Material defects**: A defective material (e.g., invalid document) can still earn a **reward 1** for applicability.  

**Cite**: Trajectory R14 (steps 1–4) confirms Check C’s dependency on `settlement_channel: direct`. Other rules require further testing.
