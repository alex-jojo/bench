---
name: multi-select-pr03-r08
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules  
**Context:**  
The organization's review policy requires evaluating supplier applications based on five attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Each check (A–F) is a Boolean function of **at most two attributes**.  

---

### **Applicability Rules**  
1. **Check E (Data processing terms)**  
   - **Applies when**:  
     - `data_access` is **anonymous** (as in the application: `data_access="anonymous"`).  
     - The material includes **purpose_limitation**, **access_control**, and **deletion** terms (observed in `facts` for this check).  
   - **Evidence**: The application’s `data_access` is anonymous, and the material’s `terms_present` includes all three required terms.  

2. **Check B (Account ownership)**  
   - **Applies when**:  
     - The applicant’s entity ID matches the account owner’s entity ID (observed: `applicant_entity_id="U1"`, `account_owner_entity_id="U1"`).  
   - **Evidence**: The entity IDs match, confirming consistency.  

3. **Check F (Onsite staff credentials)**  
   - **Applies when**:  
     - `onsite_service` is **true** (as in the application: `onsite_service=true`).  
     - The staff’s employer matches the applicant’s entity ID (observed: `employer_entity_id="U1"`).  
   - **Evidence**: `onsite_service` is true, and the employer matches the applicant’s entity ID.  

4. **Check A (Entity identity)**  
   - **Applies when**:  
     - The applicant’s name matches the credential’s name (observed: `applicant_name="S1"`, `credential_name="S1"`).  
   - **Evidence**: Names match, confirming consistency.  

5. **Check C (Direct settlement documents)**  
   - **Applies when**:  
     - `settlement_channel` is **direct** (as in the application: `settlement_channel="direct"`).  
     - The document has a valid certificate number, issuer verification, and validity on the application date (observed: `certificate_number="C1"`, `issuer_verified=true`, `valid_on_application_date=true`).  
   - **Evidence**: `settlement_channel` is direct, and all document criteria are met.  

---

### **Unresolved Cases**  
- **Check D (Platform payment authorization)**:  
  - **Untested possibility**: The check may depend on `settlement_region` (overseas) and `settlement_channel` (direct). However, no evidence from the trajectory confirms or denies its applicability.  
  - **Ruled out**: The trajectory does not include inspection results for Check D, so its applicability remains unresolved.  

- **Check D (Platform payment authorization)**:  
  - **Untested possibility**: The check may require `settlement_region` (overseas) and `settlement_channel` (direct) to trigger it. However, the trajectory does not provide evidence for this.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. For each check, use the **first valid inspection** to determine applicability:  
   - **Reward = 1** if the check applies (e.g., `data_access="anonymous"` for Check E).  
   - **Reward = 0** if the check does not apply (e.g., if `settlement_region="domestic"` and the check requires overseas settlement).  
3. **Submit a report** with:  
   - **Checks**: Only those with `reward = 1` (applicable).  
   - **Findings**: Use `finding` and `evidence_id` from the first valid inspection.  
   - **Decision**:  
     - **Approve** if all applicable checks are consistent.  
     - **Request changes** if any check is defective (e.g., `finding="defective"`).  

---

### **Key Constraints**  
- **No assumptions** about attribute interactions beyond the observed trajectory.  
- **Uninspected checks** (e.g., Check D) are not labeled.  
- **Repeated inspections** (e.g., Check E) do not confirm inapplicability.  

---

### **Citation**  
- **Trajectory R08**:  
  - Check E: `data_access="anonymous"` and `terms_present` include all three required terms.  
  - Check B: Entity IDs match (`applicant_entity_id="U1"`, `account_owner_entity_id="U1"`).  
  - Check F: `onsite_service=true` and employer matches.  
  - Check A: Applicant name matches credential.  
  - Check C: `settlement_channel="direct"` and document validity confirmed.  

This skill is grounded in the observed trajectory and adheres to the fixed review policy.
