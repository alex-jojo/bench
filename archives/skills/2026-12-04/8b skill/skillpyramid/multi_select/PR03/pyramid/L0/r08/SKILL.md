---
name: multi-select-pr03-r08
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules  
**Based on Trajectory R08 (Application P1)**  

#### **Applicability Rules Derived**  
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Observation**: Applied in R08 (reward 1). No attribute dependencies observed.  
   - **Unresolved**: Single example cannot confirm "always" but aligns with policy's fixed rules.  

2. **Check B (Account Ownership)**  
   - **Rule**: Required when `supplier_tier = "standard"`.  
   - **Observation**: Applied in R08 (reward 1; `supplier_tier` was "standard").  
   - **Unresolved**: Could also depend on `settlement_region` (overseas in R08), but no other data to confirm.  

3. **Check C (Direct Settlement Documents)**  
   - **Rule**: Required when `settlement_channel = "direct"`.  
   - **Observation**: Applied in R08 (reward 1; `settlement_channel` was "direct").  

4. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access = "anonymous"`.  
   - **Observation**: Applied in R08 (reward 1; `data_access` was "anonymous").  

5. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Required when `onsite_service = true`.  
   - **Observation**: Applied in R08 (reward 1; `onsite_service` was true).  

6. **Check D (Platform Payment Authorization)**  
   - **Rule**: **Unresolved**.  
   - **Observation**: Not inspected in R08. Could depend on `settlement_channel` (direct in R08) or `settlement_region` (overseas in R08), but no evidence.  

#### **Key Distinguishing Factors**  
- **Tested Possibilities**:  
  - Checks A, C, E, F, and B were confirmed to apply in R08 based on explicit attribute matches.  
  - Check D remains untested and cannot be inferred from this trajectory.  

- **Rules Ruled Out**:  
  - No evidence that checks depend on `supplier_tier` for checks other than B.  
  - No evidence that checks depend on `settlement_region` for checks other than B or D.  

#### **Procedure for New Applications**  
1. **Inspect Checks Based on Attributes**:  
   - Run checks A, B, C, E, and F if their conditions match (e.g., `settlement_channel = "direct"` for C).  
   - Skip D unless additional data confirms its applicability.  

2. **Submit Report**:  
   - Include only applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

#### **Unresolved Cases**  
- **Check D**: Applicability depends on unobserved attributes or rules not tested in R08.  
- **Check A**: Single example cannot confirm "always" but aligns with policy's fixed rules.  

**Citations**:  
- R08, Step 1–6: Observations for checks A, B, C, E, F.  
- Policy: Each check depends on at most two attributes, independent of other checks.
