---
name: multi-select-pr11-r15
description: |
  Supplier Review Applicability Rules with Reuse
---

### Supplier Review Applicability Rules

#### **Supported Rules**
1. **Check A (Entity Identity)**  
   - **Applicability**: Determined by `check-applicability-attribute-combinations` (see below).  
   - **Observations**: In trajectory R15 (step 1), check A was applied for a premium-tier application with a mismatch finding.  
   - **Unresolved**: No evidence rules out other tiers (e.g., standard) requiring this check.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Determined by `check-applicability-attribute-combinations` (see below).  
   - **Observations**: In trajectory R15 (step 2), check B was applied for a personal-data-access application with a consistent finding.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Determined by `check-applicability-attribute-combinations` (see below).  
   - **Observations**: In trajectory R15 (step 4), check E was applied for a personal-data-access application with consistent findings.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Determined by `check-applicability-attribute-combinations` (see below).  
   - **Observations**: In trajectory R15 (step 3), check F was applied for an onsite-service application with a consistent finding.  

#### **Untested Possibilities**
- **Check C (Direct Settlement Documents)**:  
  - **Possibility**: May depend on `settlement_channel == "direct"` or `settlement_region == "overseas"`.  
  - **Evidence**: Not tested in trajectory R15.  
- **Check D (Platform Payment Authorization)**:  
  - **Possibility**: May depend on `settlement_channel == "platform"` or `settlement_region == "overseas"`.  
  - **Evidence**: Not tested in trajectory R15.  

#### **Excluded Rules**
- **Check A**: Not required if `supplier_tier == "standard"` (no evidence in R15).  
- **Check B**: Not required if `data_access == "anonymous"` (no evidence in R15).  
- **Check E**: Not required if `data_access == "none"` (no evidence in R15).  

#### **Procedure for Application**
[reuse skill: check-applicability-attribute-combinations | when: determining check applicability | provides: attribute-based check selection]

1. **Identify Attributes**: Extract `supplier_tier`, `data_access`, `onsite_service`, `settlement_channel`, and `settlement_region` from the application.  
2. **Determine Applicability**: Use `check-applicability-attribute-combinations` to identify applicable checks (A-F) based on attribute pairs.  
3. **Inspect Checks**: Perform inspections in any order, using `inspect(application_id, check_id)`.  
4. **Submit Report**: After inspecting all applicable checks, use `submit_report` with findings and evidence IDs. Decide **approve** if all findings are consistent; otherwise, **request_changes**.  

#### **Citations**
- **Check A**: Trajectory R15, step 1 (reward 1).  
- **Check B**: Trajectory R15, step 2 (reward 1).  
- **Check E**: Trajectory R15, step 4 (reward 1).  
- **Check F**: Trajectory R15, step 3 (reward 1).  

**Note**: This skill delegates applicability logic to `check-applicability-attribute-combinations` for consistency and reuse.
