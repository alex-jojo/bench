

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Checks A–F**

Each check is required based on the following conditions derived from historical trajectories. Rules are grounded in observed patterns and validated by step rewards and findings.

---

#### **Check A: Entity identity**  
- **Rule**: Always required.  
- **Rationale**: Applied in all trajectories regardless of attributes (e.g., `data_access`, `onsite_service`, `supplier_tier`).  
- **Example**:  
  - In **R03**, even with a defective finding (`subject_identity_mismatch`), the reward was `1`, confirming applicability.  

---

#### **Check B: Account ownership**  
- **Rule**: Always required.  
- **Rationale**: Applied in all trajectories.  
- **Example**:  
  - In **R05**, a mismatch (`account_owner_mismatch`) was reported, but the reward was `1`, indicating the check is always applicable.  

---

#### **Check C: Direct settlement documents**  
- **Rule**: Required **only if** `settlement_channel` is `"direct"`.  
- **Rationale**:  
  - Applied in all trajectories where `settlement_channel` was `"direct"` (e.g., **R01**, **R02**, **R04**, **R06**).  
  - Not applied in trajectories with `settlement_channel` `"platform"` (e.g., **R12**).  
- **Example**:  
  - In **R01**, `settlement_channel` was `"direct"` → check applied with reward `0` (inapplicable due to defective material, but the check itself was required).  

---

#### **Check D: Platform payment authorization**  
- **Rule**: Required **only if** `settlement_channel` is `"platform"`.  
- **Rationale**:  
  - Applied in all trajectories where `settlement_channel` was `"platform"` (e.g., **R15**, **R16**, **R17**, **R18**).  
  - Not applied in trajectories with `settlement_channel` `"direct"` (e.g., **R01**, **R02**).  
- **Example**:  
  - In **R19**, `settlement_channel` was `"platform"` but check D was **not** applied (unresolved case; may require further data).  

---

#### **Check E: Data processing terms**  
- **Rule**: Required **only if** `data_access` is `"personal"` or `"anonymous"`.  
- **Rationale**:  
  - Applied in all trajectories with `data_access` not `"none"` (e.g., **R01**, **R02**, **R03**, **R05**, **R07**, **R15**).  
  - Not applied in trajectories with `data_access` `"none"` (e.g., **R04**, **R06**, **R14**).  
- **Example**:  
  - In **R19**, `data_access` was `"anonymous"` but check E was **not** applied (unresolved case; may require further data).  

---

#### **Check F: Onsite staff credentials**  
- **Rule**: Required **only if** `onsite_service` is `true`.  
- **Rationale**:  
  - Applied in all trajectories with `onsite_service` `true` (e.g., **R03**, **R05**, **R07**, **R10**, **R11**, **R15**).  
  - Not applied in trajectories with `onsite_service` `false` (e.g., **R01**, **R02**, **R04**, **R06**, **R12**).  
- **Example**:  
  - In **R18**, `onsite_service` was `false` but check F was **applied** (unresolved case; may require further data).  

---

### **Procedure for Submitting the Report**

1. **Inspect All Applicable Checks**:  
   - Use the rules above to determine which checks are required for the current application.  
   - Example: If `settlement_channel` is `"direct"`, inspect **Check C**.  

2. **Record Findings and Evidence IDs**:  
   - For each applicable check, call `inspect(application_id, check_id)` and save the returned `finding` and `evidence_id`.  

3. **Submit Report**:  
   - Use `submit_report(application_id, report)` with:  
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`.  
     - `decision`:  
       - `approve` if all applicable checks have `finding` `"consistent"`.  
       - `request_changes` if any applicable check has a defective finding (e.g., `"data_terms_missing"`, `"account_owner_mismatch"`).  

4. **Handle Unresolved Cases**:  
   - If a check’s applicability is unclear (e.g., **Check D** in **R19**), include it in the report and document the uncertainty in the decision rationale.  

---

### **Unresolved Cases**  
- **Check D** in **R19**: `settlement_channel` was `"platform"`, but check D was not applied.  
- **Check E** in **R19**: `data_access` was `"anonymous"`, but check E was not applied.  
- **Check F** in **R18**: `onsite_service` was `false`, but check F was applied.  

These cases require additional data or clarification to finalize the rules.  

--- 

This skill ensures consistent application of the review policy while accounting for unresolved edge cases.