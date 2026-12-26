---
name: multi-select-pr01-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicable Checks and Conditions**
1. **Check A (Entity identity)**  
   - **Applies when**: The applicant's name matches the name on the credential.  
   - **Observation**: In trajectory **R07**, `applicant_name` and `credential_name` were both `"S1"`, earning a reward of **1**.  
   - **Evidence**: `evidence_id: V1`.

2. **Check B (Account ownership)**  
   - **Applies when**: The applicant's entity ID matches the account owner's entity ID.  
   - **Observation**: In trajectory **R07**, `applicant_entity_id` and `account_owner_entity_id` were both `"U1"`, earning a reward of **1**.  
   - **Evidence**: `evidence_id: V3`.

3. **Check F (Onsite staff credentials)**  
   - **Does not apply when**: `onsite_service` is **false**.  
   - **Observation**: In trajectory **R07**, `onsite_service: false` resulted in a reward of **0** for this check.  
   - **Unresolved**: No evidence of applicability when `onsite_service: true`.

---

#### **Unresolved Conditions**
- **Check C (Direct settlement documents)**:  
  - **Possibly required** when `settlement_channel: direct` (as in **R07**), but **not inspected** in this trajectory.  
  - **Unconfirmed**: No evidence of applicability or inapplicability.

- **Check D (Platform payment authorization)**:  
  - **Possibly required** when `settlement_channel: platform`, but **not inspected** here.  
  - **Unconfirmed**: No evidence of applicability.

- **Check E (Data processing terms)**:  
  - **Possibly required** when `data_access: personal`, but in **R07**, `data_access: none` and the check was **not inspected**.  
  - **Unconfirmed**: No evidence of applicability.

---

#### **Procedure for Applying Rules**
1. **Inspect Check A** if `applicant_name` and `credential_name` are provided (always required for identity verification).  
2. **Inspect Check B** if `applicant_entity_id` and `account_owner_entity_id` are provided (always required for ownership verification).  
3. **Skip Check F** if `onsite_service: false`.  
4. **For other checks (C, D, E)**:  
   - **Check C**: Inspect if `settlement_channel: direct`.  
   - **Check D**: Inspect if `settlement_channel: platform`.  
   - **Check E**: Inspect if `data_access: personal`.  

---

#### **Report Submission**
- **Include only checks with confirmed applicability** (e.g., A, B in **R07**).  
- **Decision**:  
  - **Approve** if all applicable checks are `consistent`.  
  - **Request changes** if any applicable check is `defective`.  

---

#### **Notes**
- **Single example limitations**: Trajectory **R07** does not confirm universal rules (e.g., Check C may or may not apply when `settlement_channel: direct`).  
- **Preserve alternatives**: Uninspected checks (C, D, E) remain unresolved without additional data.  
- **Budget**: Use up to 12 calls; prioritize checks based on attribute values.  

**Cited Trajectory**: R07 (steps 1–4).
