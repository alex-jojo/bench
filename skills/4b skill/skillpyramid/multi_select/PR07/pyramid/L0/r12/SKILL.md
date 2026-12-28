---
name: multi-select-pr07-r12
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
**Based on the trajectory R12 (T11), the following rules are inferred for check applicability:**  

#### **Check A (Entity Identity)**  
- **Applicability:** Always required.  
- **Evidence:** The check was successfully inspected (reward 1) with no evidence of inapplicability. The application attributes (supplier_tier: premium, onsite_service: true) do not directly influence this check, but the check was applied in the trajectory.  

#### **Check B (Account Ownership)**  
- **Applicability:** Always required.  
- **Evidence:** The check was applied (reward 1) and found consistent. No attributes (e.g., data_access, settlement_region) are explicitly tied to this check in the trajectory.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability:** Required when **settlement_channel is "direct"**.  
- **Evidence:** The application has **settlement_channel: direct**, and the check was applied (reward 1). The check’s validity depends on this attribute.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability:** **Untested**.  
- **Evidence:** The check was not inspected in this trajectory. No evidence rules it out or in. It may depend on attributes like **settlement_region** (e.g., "overseas"), but this is unresolved.  

#### **Check E (Data Processing Terms)**  
- **Applicability:** Required when **data_access is "personal"**.  
- **Evidence:** The application has **data_access: personal**, and the check was applied (reward 1). The terms present ("purpose_limitation", "access_control", "deletion") align with this condition.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability:** Required when **onsite_service is true**.  
- **Evidence:** The application has **onsite_service: true**, and the check was applied (reward 1). The credential validity (qualification_valid: true) confirms this.  

---

### **Unresolved Cases**  
- **Check D** was not inspected in this trajectory. Its applicability depends on attributes not observed here (e.g., **settlement_region** or **platform payment**).  
- **Checks A and B** may be universally required, but this cannot be confirmed as a general rule without further evidence.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. For each check, use `inspect(application_id, check_id)` to retrieve findings and evidence.  
3. **Include only applicable checks** in the report, based on the above rules.  
4. **Submit the report** with `submit_report(application_id, report)` after completing all checks.  
5. **Decision:**  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check finds a defect (e.g., inconsistent evidence).  

---

### **Key Evidence Cited**  
- **R12, step 1–6:** Checks A, B, C, E, F were applied and found consistent.  
- **Check D:** Not inspected, no evidence.  
- **Attributes:**  
  - `settlement_channel: direct` → Check C applies.  
  - `data_access: personal` → Check E applies.  
  - `onsite_service: true` → Check F applies.  

This skill is grounded in the trajectory’s observations and the fixed policy, preserving alternative explanations for untested checks.
