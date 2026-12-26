---
name: multi-select-pr01-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Confirmed Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In trajectory `R03`, `settlement_channel` was **platform**, and the first inspection of check C returned a **reward of 0**, indicating it does not apply. This aligns with the rule that check C is only required for direct settlements.  
   - **Evidence ID:** `V1` (from `R03`, step 1).

2. **Check A (Entity identity)**  
   - **Observation:** In `R03`, check A was applied and returned a **reward of 1**, but no attributes directly correlate to its applicability (e.g., `supplier_name` is not a public attribute).  
   - **Unresolved:** The rule for check A is not yet determined. It may apply universally or depend on attributes like `data_access` or `supplier_tier`, but this requires further data.

3. **Check B (Account ownership)**  
   - **Observation:** In `R03`, check B was applied and returned a **reward of 1**. However, the public attributes do not include `entity_id` values, so its applicability condition is unclear.  
   - **Unresolved:** The rule for check B is not yet determined. It may apply universally or depend on attributes like `supplier_tier` or `data_access`, but this requires further data.

---

#### **Unresolved Cases**
- **Checks D, E, F:** No inspections were performed in `R03`, so their applicability rules are unknown.  
  - **Check D (Platform payment authorization):** Likely tied to `settlement_channel` being **platform**, but this is speculative.  
  - **Check E (Data processing terms):** May depend on `data_access` (e.g., required for `personal` access).  
  - **Check F (Onsite staff credentials):** Likely tied to `onsite_service` being **true**, but this is unverified.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on confirmed rules:**  
   - Use `inspect(P1, C)` only if `settlement_channel` is **direct**.  
2. **For unresolved checks (A, B, D, E, F):**  
   - Perform inspections and document findings. Use rewards and evidence to infer rules in future trajectories.  
3. **Submit report:**  
   - Include only checks with confirmed applicability (e.g., check C in this case) and their findings.  
   - If any applicable check has a **defective finding**, use `decision: request_changes`.  

---

#### **Caveats**
- A single trajectory cannot establish universal rules. For example, check A and B may apply universally, but this requires validation across multiple applications.  
- Avoid assuming rules based on attribute names (e.g., `data_access` ≠ requirement for check E).  
- Use `inspect` calls to gather evidence for unresolved checks in future tasks.  

**Cited Trajectory:** `R03` (steps 1–4).
