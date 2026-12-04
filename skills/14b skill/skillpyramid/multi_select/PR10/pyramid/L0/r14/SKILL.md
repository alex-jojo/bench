---
name: multi-select-pr10-r14
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

**Applicability Rules (Based on Trajectory R14):**

1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In R14, `settlement_channel` was `"direct"`, and Check C was successfully inspected with a reward of `1`. This establishes a direct link between the channel type and the requirement for direct settlement documentation.  
   - **Untested Possibility:** Whether Check C is also required for `"platform"` channels (not observed here).  
   - **Ruled Out:** No evidence suggests Check C applies when `settlement_channel != "direct"` in this case.

2. **Checks A (Entity identity) and B (Account ownership)**  
   - **Observation:** Both were inspected and rewarded (`1`) in R14, but their applicability conditions are **unresolved** due to insufficient data.  
   - **Untested Possibility:** These checks might always apply (e.g., for all applications) or depend on other attributes (e.g., `supplier_tier == "premium"` as in R14).  
   - **Ruled Out:** No evidence links them to specific attributes like `data_access` or `onsite_service` in this case.

3. **Checks D (Platform payment authorization), E (Data processing terms), F (Onsite staff credentials)**  
   - **Observation:** Not inspected in R14.  
   - **Untested Possibility:**  
     - Check D might apply if `settlement_channel == "platform"`.  
     - Check E might apply if `data_access != "none"`.  
     - Check F might apply if `onsite_service == true`.  
   - **Ruled Out:** No evidence of applicability in R14 due to the current application’s attributes (`settlement_channel == "direct"`, `data_access == "none"`, `onsite_service == false`).

---

### Procedure for Applying Rules

1. **Inspect Check C** if `settlement_channel == "direct"`.  
   - Use `inspect(application_id, "C")` and include findings in the report.  

2. **Inspect Checks A and B** unconditionally (based on R14), but **preserve alternative explanations** for their applicability.  

3. **Skip Checks D, E, F** in this case, as their conditions (`settlement_channel == "platform"`, `data_access != "none"`, `onsite_service == true`) are not met.  

4. **Submit Report:**  
   - Include only applicable checks (e.g., A, B, C in R14).  
   - Use `submit_report(application_id, { checks: [...], decision: "approve" })` if all findings are consistent.  

---

### Notes  
- **Single Example Limitation:** R14 provides insufficient data to confirm rules for Checks A, B, D, E, F.  
- **Preserve Alternatives:** For example, Check A might depend on `supplier_tier == "premium"` (as in R14) or always apply.  
- **No Always/Never Rules:** A single example cannot establish universal applicability.  

**Cited Evidence:** Trajectory R14 (steps 1–3, reward=1 for Checks A, B, C).
