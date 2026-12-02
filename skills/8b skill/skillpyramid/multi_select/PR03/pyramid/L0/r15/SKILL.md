---
name: multi-select-pr03-r15
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

**Applicability Rules for Checks (Based on Trajectory R15):**

1. **Check C (Direct settlement documents):**  
   - **Applicable when** `settlement_channel == "direct"`.  
   - **Evidence:** Trajectory R15, Step 1 (reward 1). The application has `settlement_channel: "direct"`, and the check was successfully inspected.  
   - **Untested Possibility:** Could this depend on `settlement_region`? No evidence in R15 rules this out, but the direct channel is explicitly tied to the check.

2. **Check D (Platform payment authorization):**  
   - **Not applicable when** `settlement_channel == "direct"`.  
   - **Evidence:** Trajectory R15, Step 5 (reward 0). The application has `settlement_channel: "direct"`, and the check was explicitly ruled out.  
   - **Untested Possibility:** Could this depend on `settlement_region`? No evidence in R15 rules this out, but the direct channel explicitly excludes it.

3. **Check E (Data processing terms):**  
   - **Applicable when** `data_access == "personal"`.  
   - **Evidence:** Trajectory R15, Step 2 (reward 1). The application has `data_access: "personal"`, and the check was successfully inspected.  
   - **Untested Possibility:** Could this depend on `supplier_tier`? No evidence in R15 rules this out, but the personal data access is explicitly tied to the check.

4. **Check F (Onsite staff credentials):**  
   - **Applicable when** `onsite_service == true`.  
   - **Evidence:** Trajectory R15, Step 3 (reward 1). The application has `onsite_service: true`, and the check was successfully inspected.  
   - **Untested Possibility:** Could this depend on `supplier_tier`? No evidence in R15 rules this out, but the onsite service flag is explicitly tied to the check.

5. **Check B (Account ownership):**  
   - **Applicable when** `supplier_tier == "standard"`.  
   - **Evidence:** Trajectory R15, Step 4 (reward 1). The application has `supplier_tier: "standard"`, and the check was successfully inspected.  
   - **Untested Possibility:** Could this depend on `settlement_region`? No evidence in R15 rules this out, but the tier is explicitly tied to the check.

6. **Check A (Entity identity):**  
   - **Always applicable** (no attribute dependency).  
   - **Evidence:** Trajectory R15, Step 6 (reward 1). The check was successfully inspected regardless of attributes.  
   - **Untested Possibility:** Could this depend on `settlement_region` or other attributes? No evidence in R15 rules this out, but the check was applied unconditionally.

---

**Procedure for Applying Rules and Submitting the Report:**
1. **Determine Applicability:**  
   - For each check, evaluate its condition based on the five attributes. For example, use `settlement_channel == "direct"` for Check C.  
   - If the condition is met, inspect the check; otherwise, skip it.  

2. **Inspect Applicable Checks:**  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  

3. **Submit Report:**  
   - Use `submit_report(application_id, report)` with only applicable checks, their findings, and evidence IDs.  
   - Decide `approve` if all findings are consistent; otherwise, use `request_changes`.  

**Unresolved Cases:**  
- **Check D:** Could depend on `settlement_region` (e.g., overseas vs. domestic), but no evidence in R15 to confirm.  
- **Check E:** Could depend on `supplier_tier`, but no evidence in R15 to confirm.  
- **Check B:** Could depend on `settlement_region`, but no evidence in R15 to confirm.  

**Citations:**  
- Trajectory R15, Steps 1–6 and Step 7 (submission).  
- All rules are inferred from the first successful inspection of each check in this episode.  

**Note:** This skill is provisional and may require refinement with additional data.
