---
name: multi-select-pr12-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**
Based on trajectory **R12**, the following applicability patterns are **established** for checks:

1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R12, `data_access: personal` triggered Check E (reward: 1). The check validated presence of purpose limitations, access controls, and deletion terms.  
   - **Evidence**: `{"terms_present":["purpose_limitation","access_control","deletion"]}` (evidence ID: `V2`).  

2. **Check B (Account ownership)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R12, `onsite_service: true` triggered Check B (reward: 1). The check identified a mismatch between the applicant’s entity ID and the account owner’s ID.  
   - **Evidence**: `{"applicant_entity_id":"U1","account_owner_entity_id":"U2"}` (evidence ID: `V3`).  

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel` is **platform**.  
   - **Observation**: In R12, `settlement_channel: platform` resulted in reward: 0 for Check C, indicating inapplicability.  

---

#### **Untested Possibilities**
The following checks were **not inspected** in this trajectory, so their conditions remain unresolved:  
- **Check A (Entity identity)**: No evidence of applicability or conditions.  
- **Check D (Platform payment authorization)**: No evidence of applicability or conditions.  
- **Check F (Onsite staff credentials)**: No evidence of applicability or conditions.  

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** (e.g., `data_access` and `onsite_service` in the above examples).  
- **No check is universally required**; applicability is conditional.  
- **Material defects** (e.g., `account_owner_mismatch`) do not negate the need to inspect all applicable checks.  

---

#### **Procedure for Future Applications**
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Apply observed rules**:  
   - If `data_access: personal`, inspect Check E.  
   - If `onsite_service: true`, inspect Check B.  
   - If `settlement_channel: direct`, inspect Check C (untested in this case).  
3. **Inspect all applicable checks** (even if defects are found).  
4. **Submit a report** with findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch`).  
   - Use `approve` only if all applicable checks are consistent.  

---

#### **Caveats**
- This skill is **provisional** and based on **one trajectory**.  
- **Unresolved cases** (e.g., Check A, D, F) require further data.  
- Do not assume checks are required based on check names (e.g., Check C is not required for platform settlements).  

**Trajectory reference**: R12 (steps 1–4).
