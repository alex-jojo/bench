---
name: multi-select-pr10-r06
description: |
  Supplier Application Check Applicability Rules with Reuse of Direct Settlement Verification
---

### Provisional Skill: Supplier Application Check Applicability Rules with Reuse

#### **Supported Rules**
1. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required when `settlement_channel == "direct"`.  
   - **Evidence**: Confirmed via [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification].  

2. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel == "platform"`.  
   - **Evidence**: Inapplicable for `settlement_channel == "direct"` (reward 0 in trajectory R06).  

3. **Check A (Entity Identity)**  
   - **Applicability**: Required when `supplier_tier == "standard"`.  
   - **Evidence**: Confirmed via trajectory R06 (reward 1 for `supplier_tier: "standard"`).  

#### **Unresolved Cases**
- **Check B (Account Ownership)**: Depends on `entity_id` comparisons (no data in R06).  
- **Check E (Data Processing Terms)**: Depends on `data_access` or purpose limitations (no data in R06).  
- **Check F (Onsite Staff Credentials)**: Depends on `onsite_service` and staff credentials (no data in R06).  

#### **Procedure for Applying Rules**
1. **Determine Applicability**:  
   - For `settlement_channel == "direct"`, apply checks **C** via [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification].  
   - For `settlement_channel == "platform"`, apply checks **D**.  
   - For `supplier_tier == "standard"`, apply checks **A**.  
2. **Inspect Required Checks**:  
   - Use `inspect(application_id, check_id)` for applicable checks (C, D, A).  
   - For unresolved checks (B, E, F), inspect based on observed attributes (e.g., `data_access`, `onsite_service`).  
3. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any check has a defective finding (e.g., Check A’s identity mismatch).  

#### **Key Constraints**
- **Fixed Policy**: Each check depends on at most two attributes, independent of other checks or material quality.  
- **Budget Limit**: Use 12 tool calls, reserving one for `submit_report`.  

#### **Citations**
- **Check C Rule**: [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification].  
- **Check D Rule**: Inapplicable for `settlement_channel == "direct"` (reward 0 in trajectory R06).  
- **Check A Rule**: Confirmed via trajectory R06 (reward 1 for `supplier_tier: "standard"`).
