---
name: multi-select-pr05-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R05**
1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R05, `settlement_channel` was `"platform"`, and the first inspection of Check D returned `reward=1` (applicable).  
   - **Evidence**: `observation.facts` confirmed `authorized_entity_id` matched the applicant, and `signature_verified` was true.  
   - **Unresolved**: No evidence of inapplicability when `settlement_channel` is `"platform"`.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R05, `onsite_service` was `true`, and the first inspection of Check F returned `reward=1` (applicable).  
   - **Evidence**: `observation.facts` confirmed `employer_entity_id` matched the applicant and `qualification_valid` was true.  
   - **Unresolved**: No evidence of inapplicability when `onsite_service` is `true`.  

---

#### **Untested Possibilities and Alternatives**
- **Check A (Entity Identity)**  
  - **Observed**: Applied in R05 (`reward=1`), but no attributes were explicitly tied to its applicability.  
  - **Unresolved**: Could be always required, or conditional on attributes like `supplier_name` (not tracked in public attributes).  

- **Check B (Account Ownership)**  
  - **Observed**: Applied in R05 (`reward=1`), but no attributes were explicitly tied to its applicability.  
  - **Unresolved**: Could be always required, or conditional on `data_access` (e.g., `"personal"`).  

- **Check C (Direct Settlement Documents)**  
  - **Unobserved**: Not inspected in R05.  
  - **Hypothesis**: Likely applies when `settlement_channel == "direct"`, but this remains untested.  

- **Check E (Data Processing Terms)**  
  - **Unobserved**: Not inspected in R05.  
  - **Hypothesis**: May apply when `data_access == "personal"`, but this remains untested.  

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - For `settlement_channel == "platform"` → Inspect **Check D**.  
   - For `onsite_service == true` → Inspect **Check F**.  
   - For other checks (A, B, C, E), use additional evidence or repeat inspections if attributes suggest relevance (e.g., `data_access == "personal"` for E).  

2. **Submit Report**:  
   - Include only checks with `reward=1` (applicable) and their `finding`/`evidence_id`.  
   - Use `decision: "approve"` if all applicable checks are consistent; otherwise, `request_changes`.  

3. **Reserve Calls**:  
   - Allow up to 12 calls (including inspections and submission). Prioritize checks with confirmed attribute dependencies (D, F) first.  

---

#### **Limitations**
- **Single Example Constraints**: No definitive "always" or "never" rules can be inferred from R05 alone.  
- **Missing Data**: No observations for Checks C, E, or attribute-based triggers for A/B.  
- **Alternative Explanations**: Check A/B applicability may depend on untracked attributes (e.g., `supplier_name`, `account_owner_entity_id`).  

**Cite**: Trajectory R05 (steps 1–5), `observation.reward=1` for D/F, and attributes `settlement_channel="platform"`, `onsite_service=true`.
