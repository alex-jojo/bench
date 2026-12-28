---
name: multi-select-pr06-r03
description: |
  Provisional Skill: Determining Applicability of Supplier Checks Based on Public Attributes
---

### Provisional Skill: Determining Applicability of Supplier Checks Based on Public Attributes  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Always required** (independent of attributes).  
   - **Observation**: Applied in this episode, found a mismatch (applicant name "S1" vs. credential name "S2").  
   - **Evidence**: `evidence_id: V5`, `finding: subject_identity_mismatch`.  

2. **Check B (Account Ownership)**  
   - **Always required** (independent of attributes).  
   - **Observation**: Applied in this episode, found consistent match between entity IDs.  
   - **Evidence**: `evidence_id: V6`, `finding: consistent`.  

3. **Check C (Direct Settlement Documents)**  
   - **Required when** `settlement_region = "overseas"` **and** `settlement_channel = "platform"`.  
   - **Observation**: Applied in this episode (both attributes match), found consistent document details.  
   - **Evidence**: `evidence_id: V2`, `finding: consistent`.  

4. **Check D (Platform Payment Authorization)**  
   - **Required when** `settlement_channel = "platform"`.  
   - **Observation**: Applied in this episode (attribute matches), found consistent authorization details.  
   - **Evidence**: `evidence_id: V3`, `finding: consistent`.  

5. **Check E (Data Processing Terms)**  
   - **Required when** `data_access = "anonymous"`.  
   - **Observation**: Applied in this episode (attribute matches), found consistent terms (purpose limitation, access control, deletion).  
   - **Evidence**: `evidence_id: V1`, `finding: consistent`.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required when** `onsite_service = false`.  
   - **Observation**: Applied in this episode (attribute matches), found consistent staff credentials.  
   - **Evidence**: `evidence_id: V4`, `finding: consistent`.  

---

#### **Untested Possibility vs. Ruled-Out Cases**  
- **Untested possibility**: A check might depend on a combination of attributes not observed here (e.g., `settlement_region = "domestic"` and `data_access = "personal"`). However, this case does not provide evidence for such scenarios.  
- **Ruled-out cases**:  
  - **Check C** is not required if `settlement_region ≠ "overseas"` or `settlement_channel ≠ "platform"`.  
  - **Check D** is not required if `settlement_channel ≠ "platform"`.  
  - **Check E** is not required if `data_access ≠ "anonymous"`.  
  - **Check F** is not required if `onsite_service = true`.  

---

#### **Alternative Explanations Preserved**  
- **Check A** and **Check B** are always required, regardless of attributes, as per the policy.  
- **Checks C, D, E, F** depend on specific attribute combinations, but their applicability is determined solely by the observed attributes in this case.  

---

#### **Procedure for Applying Rules**  
1. For each check, evaluate the public attributes:  
   - **Check A/B**: Always apply.  
   - **Check C**: If `settlement_region = "overseas"` and `settlement_channel = "platform"`.  
   - **Check D**: If `settlement_channel = "platform"`.  
   - **Check E**: If `data_access = "anonymous"`.  
   - **Check F**: If `onsite_service = false`.  
2. Submit findings and evidence IDs for all applicable checks.  
3. If any check yields a "defective" finding (e.g., `subject_identity_mismatch`), use `request_changes`; otherwise, approve.  

---

#### **Citation**  
- **Trajectory ID**: `R03`  
- **Step 5**: Check A applied, mismatch found.  
- **Step 6**: Check B applied, consistent match found.  
- **Step 2**: Check C applied, consistent document details.  
- **Step 3**: Check D applied, consistent authorization.  
- **Step 1**: Check E applied, consistent terms.  
- **Step 4**: Check F applied, consistent credentials.  

This skill is grounded in the observed conditions and policy rules from the provided trajectory.
