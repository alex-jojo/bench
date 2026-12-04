---
name: multi-select-pr04-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules (based on observed trajectory R12):**

1. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R12, `settlement_channel` was `direct`, and the check was applied (`reward=1`).  
   - **Evidence ID:** `V3` (from step 3).

2. **Check E (Data processing terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** In R12, `data_access` was `personal`, and the check was applied (`reward=1`).  
   - **Evidence ID:** `V1` (from step 1).

3. **Check F (Onsite staff credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R12, `onsite_service` was `true`, and the check was applied (`reward=1`).  
   - **Evidence ID:** `V2` (from step 2).

4. **Check A (Entity identity), B (Account ownership), D (Platform payment authorization):**  
   - **Unresolved conditions:** No clear dependency on attributes was observed in this trajectory.  
   - **Alternative explanations:**  
     - **Check A** might always apply (e.g., for identity verification), but this cannot be confirmed with one example.  
     - **Check B** may depend on `supplier_tier` (e.g., `premium` in R12), but this is speculative.  
     - **Check D** may apply when `settlement_channel` is `platform`, but no such case was observed here.

---

### Procedure for Applying Rules

1. **Determine applicable checks:**  
   [reuse skill: determine-check-applicability-based-on-attributes | when: determining check applicability based on attributes | provides: list of applicable check IDs]

2. **Inspect checks based on the determined list:**  
   - For each applicable check, perform the inspection using the `inspect` tool.  
   - Record findings and evidence IDs as per the inspection results.

3. **Handle unresolved checks (A, B, D):**  
   - **Check A:** Inspect if required by policy (e.g., always required).  
   - **Check B:** Inspect if `supplier_tier` is `premium` (tentative).  
   - **Check D:** Inspect if `settlement_channel` is `platform` (tentative).  

4. **Submit report:**  
   - Include all checks with findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid` in R12).  

---

### Notes

- **Unconfirmed rules:** A, B, D require additional data to determine dependencies.  
- **Defect handling:** A defective finding (e.g., `onsite_qualification_invalid`) does not negate the requirement to inspect all applicable checks.  
- **Budget constraint:** Use ≤12 tool calls, including submission.  

**Cited Trajectory:** R12 (steps 1–6).
