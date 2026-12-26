---
name: multi-select-pr02-r10
description: |
  Provisional Skill: Supplier Application Review Policy (PR01_multi_v1)
---

### Provisional Skill: Supplier Application Review Policy (PR01_multi_v1)

#### **Applicability Rules (Inferred from Trajectory R10)**

1. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In R10, `settlement_channel` was `"direct"`, and Check D received a **reward of 0** on first inspection. This suggests the check is **not required** for direct settlements.  
   - **Untested Possibility**: Whether Check D applies for `"overseas"` settlements (this case had `settlement_region == "overseas"` but `settlement_channel == "direct"`).  

2. **Check A: Entity Identity**  
   - **Applies when**: `supplier_name` matches `credential_name` (observed as true in R10).  
   - **Reward**: 1 (applicable).  
   - **Unresolved**: No explicit attribute linkage (e.g., `supplier_tier` or `data_access`) was tested. May apply universally or depend on unobserved conditions.  

3. **Check B: Account Ownership**  
   - **Applies when**: `applicant_entity_id` matches `account_owner_entity_id` (true in R10).  
   - **Reward**: 1 (applicable).  
   - **Unresolved**: No attribute linkage confirmed (e.g., `supplier_tier == "premium"` in this case).  

4. **Checks C, E, F**  
   - **No evidence of applicability** in R10.  
   - **Untested Possibility**: May depend on attributes like `data_access == "personal"` (Check E), `onsite_service == true` (Check F), or document validity (Check C).  

---

#### **Procedure for Applying Rules**  
1. **Inspect Check D** first if `settlement_channel == "platform"` (reward 1 if applicable).  
2. **Inspect Check A** if `supplier_name` and `credential_name` are provided (reward 1 if consistent).  
3. **Inspect Check B** if `applicant_entity_id` matches `account_owner_entity_id` (reward 1 if consistent).  
4. **Skip Checks C, E, F** unless attributes like `data_access == "personal"` or `onsite_service == true` are present (untested in R10).  

---

#### **Reporting**  
- **Decision**:  
  - `approve` if all applicable checks (A, B) are consistent.  
  - `request_changes` if any applicable check (e.g., D, C, E, F) has a defective finding.  
- **Evidence**: Include `evidence_id` from successful inspections (e.g., `V2` for Check A, `V3` for Check B).  

---

#### **Unresolved Cases**  
- **Check D**: No data on `"platform"` settlements.  
- **Checks C, E, F**: No attributes triggered them in R10.  
- **Check A/B**: No explicit attribute linkage confirmed (e.g., `supplier_tier`, `data_access`).  

**Cite**: Trajectory R10 (steps 1–4), reward annotations, and material facts.
