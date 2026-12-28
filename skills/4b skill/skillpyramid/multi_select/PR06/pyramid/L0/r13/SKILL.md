---
name: multi-select-pr06-r13
description: |
  Provisional Skill: Applicability Rules for Supplier Checks
---

### Provisional Skill: Applicability Rules for Supplier Checks

**Checks A, B, C, E, F apply based on specific attributes, while D does not apply when settlement_channel is direct.**

#### **Check A (Entity Identity)**
- **Applicability**: Requires `supplier_tier` to be **premium**.  
- **Observation**: Applied when `supplier_tier` is **premium** (reward 1).  
- **Evidence**: Consistent match between supplier name and credential (evidence ID: V5).  

#### **Check B (Account Ownership)**
- **Applicability**: Requires `supplier_tier` to be **premium**.  
- **Observation**: Applied when `supplier_tier` is **premium** (reward 1).  
- **Evidence**: Consistent match between applicant and account owner entity IDs (evidence ID: V6).  

#### **Check C (Direct Settlement Documents)**
- **Applicability**: Requires `settlement_channel` to be **direct**.  
- **Observation**: Applied when `settlement_channel` is **direct** (reward 1).  
- **Evidence**: Valid certificate, issuer verification, and validity on application date (evidence ID: V3).  

#### **Check D (Platform Payment Authorization)**
- **Applicability**: **Does not apply** when `settlement_channel` is **direct**.  
- **Observation**: Inspected but not applicable (reward 0).  
- **Evidence**: Consistent findings, but no reward indicates inapplicability (evidence ID: V2).  

#### **Check E (Data Processing Terms)**
- **Applicability**: Requires `data_access` to be **personal**.  
- **Observation**: Applied when `data_access` is **personal** (reward 1).  
- **Evidence**: Presence of purpose limitation, access control, and deletion terms (evidence ID: V1).  

#### **Check F (Onsite Staff Credentials)**
- **Applicability**: Requires `onsite_service` to be **true**.  
- **Observation**: Applied when `onsite_service` is **true** (reward 1).  
- **Evidence**: Employer entity ID matches, but qualification is invalid (evidence ID: V4).  

---

### Unresolved Cases and Alternatives  
- **Check D**: The reward of 0 for a consistent finding suggests that the policy explicitly excludes platform payment checks when `settlement_channel` is **direct**. This aligns with the observed inapplicability.  
- **Check F**: While `onsite_service` is true, the finding is invalid. The check’s applicability depends only on `onsite_service`, not the validity of credentials.  

### Procedure for New Applications  
1. **Check A**: If `supplier_tier` is **premium**, apply.  
2. **Check B**: If `supplier_tier` is **premium**, apply.  
3. **Check C**: If `settlement_channel` is **direct**, apply.  
4. **Check D**: If `settlement_channel` is **platform**, apply.  
5. **Check E**: If `data_access` is **personal**, apply.  
6. **Check F**: If `onsite_service` is **true**, apply.  

**Decision**: Submit a report with all applicable checks, including findings and evidence IDs. If any finding is defective (e.g., Check F), use `request_changes`.  

**Citation**: Trajectory ID: R13, Steps 1–7.
