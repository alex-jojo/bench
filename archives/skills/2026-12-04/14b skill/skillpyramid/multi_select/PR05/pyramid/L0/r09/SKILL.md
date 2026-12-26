---
name: multi-select-pr05-r09
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### **Applicability Rules**
Based on the trajectory **R09**, the following checks apply under the observed conditions:

1. **Check A (Entity identity)**  
   - **Applies when**: Always required (no attributes explicitly trigger it, but it was applied in this case).  
   - **Observation**: Applied despite no clear attribute linkage.  
   - **Evidence**: `{"applicant_name": "S1", "credential_name": "S2"}` (mismatch found).  

2. **Check B (Account ownership)**  
   - **Applies when**: `settlement_region == "overseas"`.  
   - **Observation**: Applied here (`settlement_region: overseas`).  
   - **Evidence**: `{"applicant_entity_id": "U1", "account_owner_entity_id": "U1"}` (match found).  

3. **Check C (Direct settlement documents)**  
   - **Unobserved**: Not inspected in this trajectory.  
   - **Possibility**: May apply when `settlement_channel == "direct"` (untested).  

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`.  
   - **Observation**: Applied here (`settlement_channel: platform`).  
   - **Evidence**: `{"authorized_entity_id": "U1", "signature_verified": true}` (consistent).  

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`.  
   - **Observation**: Applied here (`data_access: personal`).  
   - **Evidence**: Terms `["purpose_limitation", "access_control", "deletion"]` present.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`.  
   - **Observation**: Applied here (`onsite_service: true`).  
   - **Evidence**: `{"employer_entity_id": "U1", "qualification_valid": true}` (consistent).  

---

#### **Unresolved Cases**
- **Check A**: No attribute linkage is evident. Requires further data to confirm if it is always required or tied to other attributes (e.g., `data_access` or `supplier_tier`).  
- **Check C**: Unobserved in this trajectory. Needs testing when `settlement_channel == "direct"`.  

---

#### **Procedure for New Applications**
1. **Inspect checks based on attributes**:
   - **Check A**: Always inspect.  
   - **Check B**: If `settlement_region == "overseas"`.  
   - **Check C**: If `settlement_channel == "direct"`.  
   - **Check D**: If `settlement_channel == "platform"`.  
   - **Check E**: If `data_access == "personal"`.  
   - **Check F**: If `onsite_service == true`.  

2. **Submit report**:
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check A’s `subject_identity_mismatch`).  

---

#### **Citations**
- **Trajectory R09**:  
  - Step 1: Check E applied (`data_access: personal`).  
  - Step 2: Check A applied (no attribute trigger).  
  - Step 3: Check D applied (`settlement_channel: platform`).  
  - Step 4: Check F applied (`onsite_service: true`).  
  - Step 5: Check B applied (`settlement_region: overseas`).  

**Note**: This skill is provisional and requires validation with additional trajectories.
