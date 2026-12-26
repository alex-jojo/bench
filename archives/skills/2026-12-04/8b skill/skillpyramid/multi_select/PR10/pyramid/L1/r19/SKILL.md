---
name: multi-select-pr10-r19
description: |
  Supplier Application Review Rules with Direct Settlement Check (reused Check C)
---

### Provisional Skill: Supplier Application Review Rules with Direct Settlement Check

#### **Applicability Rules Inferred from Trajectory R19**
1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access == "anonymous"`  
     - In the observed case, `data_access` was "anonymous," and check A was applied (reward 1).  
     - **Unresolved**: No evidence rules out applicability for other `data_access` values (e.g., "none" or "personal").  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `settlement_region == "overseas"` and `settlement_channel == "platform"`  
     - In the observed case, both attributes matched, and check B was applied (reward 1).  
     - **Unresolved**: No evidence confirms or denies applicability for other combinations (e.g., "overseas" with "direct").  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel == "direct"`  
     - [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct Settlement Documents Check]  
     - **Unresolved**: No evidence confirms applicability for other `settlement_channel` values (e.g., "platform").  

4. **Check F (Onsite Staff Credentials)**  
   - **Inapplicable when**: `onsite_service == false`  
     - In the observed case, `onsite_service` was false, and check F was not applied (reward 0).  
     - **Unresolved**: No evidence confirms applicability when `onsite_service == true`.  

#### **Excluded Possibilities**  
- **Check D (Platform Payment Authorization)**: No observations in this trajectory. Applicability depends on unresolved attributes (e.g., `settlement_channel == "platform"`).  
- **Check E (Data Processing Terms)**: No observations in this trajectory. Applicability depends on unresolved attributes (e.g., `data_access` or `supplier_tier`).  

#### **Procedure for Applying Rules**  
1. **Inspect checks A, B, and C first** based on the inferred rules.  
2. **Skip checks D, E** unless additional attributes (e.g., `settlement_channel == "platform"` or `data_access == "personal"`) are confirmed.  
3. **Submit a report** with applicable checks and findings, using evidence IDs from successful inspections.  
4. **Decision**: Use `request_changes` if any applicable check has a defective finding (e.g., check B's "account_owner_mismatch").  

#### **Citations**  
- **Check A**: Trajectory R19, step 1 (reward 1, `data_access == "anonymous"`).  
- **Check B**: Trajectory R19, step 2 (reward 1, `settlement_region == "overseas"` and `settlement_channel == "platform"`).  
- **Check F**: Trajectory R19, step 3 (reward 0, `onsite_service == false`).  

#### **Unresolved Cases**  
- Applicability of checks D, E depends on attributes not observed in this trajectory.  
- Rules for checks A, B, C, and F are provisional and require further validation.
