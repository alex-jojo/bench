---
name: multi-select-pr03-r06
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from Trajectory R06**
1. **Check A (Entity Identity)**  
   - **Observation**: Inspected and rewarded (reward=1) for application `P1` with `supplier_tier="premium"`.  
   - **Established**: No direct link to public attributes (settlement_region, settlement_channel, etc.) in this case.  
   - **Unresolved**: Cannot confirm if applicability depends on any attributes. Single example does not establish a rule.  
   - **Alternative**: May always apply, but untested.

2. **Check B (Account Ownership)**  
   - **Observation**: Inspected and rewarded (reward=1) for `supplier_tier="premium"`.  
   - **Rule**: Applicable if `supplier_tier="premium"`.  
   - **Evidence**: Trajectory R06, step 3.  
   - **Untested**: Could depend on additional attributes (e.g., `settlement_region`), but not confirmed.

3. **Check E (Data Processing Terms)**  
   - **Observation**: Inspected and rewarded (reward=1) for `data_access="anonymous"`.  
   - **Rule**: Applicable if `data_access ≠ "none"`.  
   - **Evidence**: Trajectory R06, step 2.  
   - **Defective Finding**: "data_terms_missing" (terms lacked "deletion_terms").

4. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Inspected and rewarded (reward=1) for `onsite_service=true`.  
   - **Rule**: Applicable if `onsite_service=true`.  
   - **Evidence**: Trajectory R06, step 4.  

#### **Untested Possibilities**
- **Check C (Direct Settlement Documents)**: No inspection in R06. Applicability depends on `settlement_channel="direct"` (per tool description), but unconfirmed.  
- **Check D (Platform Payment Authorization)**: No inspection in R06. Applicability depends on `settlement_channel="platform"` (per tool description), but unconfirmed.  

#### **Rules Explicitly Ruled Out**
- **Check A**: Not tied to any public attributes in this case. Cannot assume it is always or never applicable.  
- **Check E**: Not applicable if `data_access="none"` (e.g., a future case with `data_access="none"` would skip this check).  

#### **Procedure for New Applications**
1. **Check Applicability**:  
   - **Check B**: If `supplier_tier="premium"`, inspect.  
   - **Check E**: If `data_access ≠ "none"`, inspect.  
   - **Check F**: If `onsite_service=true`, inspect.  
   - **Check C**: If `settlement_channel="direct"`, inspect.  
   - **Check D**: If `settlement_channel="platform"`, inspect.  
   - **Check A**: Inspect unconditionally (no attribute dependency confirmed).  

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `request_changes` if any check has a defective finding (e.g., Check E's "data_terms_missing").  
   - Final decision: `approve` if no defects, `request_changes` otherwise.  

#### **Citations**
- **Check B**: Trajectory R06, step 3 (reward=1 for `supplier_tier="premium"`).  
- **Check E**: Trajectory R06, step 2 (reward=1 for `data_access="anonymous"`).  
- **Check F**: Trajectory R06, step 4 (reward=1 for `onsite_service=true`).  

#### **Unresolved Cases**
- **Check A**: Applicability rule not determined.  
- **Check C/D**: Applicability rules depend on `settlement_channel`, but untested.  

This skill is provisional and requires further validation across additional trajectories to confirm rules for all checks.
