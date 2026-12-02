---
name: multi-select-pr12-r19
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check C (Direct Settlement Documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Trajectory R19, Step 2 (reward 1). The application has `settlement_channel: "direct"`, and the check was applicable.  
   - **Unresolved**: No counterexamples observed.  

2. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Evidence**: Trajectory R19, Step 3 (reward 1). The application has `supplier_tier: "premium"`, and the check was applicable.  
   - **Unresolved**: No counterexamples observed.  

3. **Check E (Data Processing Terms)**  
   - **Does not apply when**: `data_access == "none"`  
   - **Evidence**: Trajectory R19, Step 1 (reward 0). The application has `data_access: "none"`, and the check was inapplicable.  
   - **Unresolved**: Could depend on other attributes (e.g., `settlement_region` or `onsite_service`).  

4. **Check F (Onsite Staff Credentials)**  
   - **Does not apply when**: `onsite_service == false`  
   - **Evidence**: Trajectory R19, Step 3 (check not inspected, but application has `onsite_service: false`).  
   - **Unresolved**: Requires verification via inspection.  

5. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Unresolved**: No observations in this trajectory.  

6. **Check B (Account Ownership)**  
   - **Unresolved**: No observations in this trajectory.  

---

#### **Procedure for Applying Rules**  
1. **Determine Applicability**:  
   - Inspect **Check C** if `settlement_channel == "direct"`.  
   - Inspect **Check A** if `supplier_tier == "premium"`.  
   - Skip **Check E** if `data_access == "none"`.  
   - Skip **Check F** if `onsite_service == false`.  

2. **Inspect Required Checks**:  
   - Use `inspect(application_id, check_id)` for applicable checks.  
   - Collect findings and evidence IDs from successful inspections.  

3. **Submit Report**:  
   - Use `submit_report` with all applicable checks, findings, and evidence IDs.  
   - Decide `approve` if all findings are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases**  
- **Check D**: Requires observation of `settlement_channel == "platform"`.  
- **Check B**: Requires observation of entity ID or account ownership attributes.  
- **Check E**: Could depend on additional attributes (e.g., `settlement_region` or `onsite_service`).  

#### **Notes**  
- A single example (R19) cannot establish universal rules.  
- **Check E**’s inapplicability in R19 may depend on `data_access`, but other conditions (e.g., `settlement_region`) could override it.  
- **Check F**’s applicability requires explicit inspection.  

**Cite**: Trajectory R19, Steps 1–4.
