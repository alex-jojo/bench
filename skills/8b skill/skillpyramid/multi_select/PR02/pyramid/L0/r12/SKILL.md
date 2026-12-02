---
name: multi-select-pr02-r12
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check D (Platform Payment Authorization)**  
   - **Applicability Condition**: `settlement_channel == "platform"`  
   - **Observation**: In the recorded instance (trajectory R12, step 1), the check was applied when `settlement_channel` was "platform". This aligns with the policy that checks depend on at most two attributes.  
   - **Unresolved**: No counterexamples exist in this trajectory to rule out other conditions (e.g., `settlement_region` or `supplier_tier` influencing applicability).  

2. **Check B (Account Ownership)**  
   - **Applicability Condition**: Unresolved.  
   - **Observation**: The check was applied (trajectory R12, step 2), but the attributes influencing its applicability are not explicitly tied to the recorded values (`settlement_region`, `settlement_channel`, etc.).  
   - **Untested Possibilities**: Could depend on `supplier_tier` or `data_access`, but this requires further validation.  

3. **Check A (Entity Identity)**  
   - **Applicability Condition**: Unresolved.  
   - **Observation**: The check was applied (trajectory R12, step 3), but the finding revealed a mismatch between the applicant's name and credential. This does not indicate applicability rules but highlights material validity.  
   - **Untested Possibilities**: Could depend on `onsite_service` or `data_access`, but this requires additional data.  

4. **Checks C, E, F**  
   - **Applicability Condition**: Unresolved.  
   - **Observation**: These checks were not inspected in the recorded trajectory. Their applicability cannot be inferred from this single instance.  

#### **Material Validity and Decision Logic**
- **Defective Findings**:  
  - Check A's finding ("subject_identity_mismatch") indicates a material defect, necessitating a "request_changes" decision (trajectory R12, step 4).  
- **Report Submission**:  
  - All applicable checks (A, B, D) were included in the report, even after identifying a defect.  

#### **Unresolved Cases**
- **Check D**: While the observed condition (`settlement_channel == "platform"`) aligns with its application, no other scenarios are tested.  
- **Checks B, A, E, F**: No attributes or conditions are explicitly tied to their applicability in this instance.  

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Apply Check D if `settlement_channel == "platform"`.  
   - For other checks (B, A, E, F), inspect based on observed patterns or additional data.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use "request_changes" if any findings are defective.  

#### **Citations**
- Trajectory R12 (steps 1–4) establishes applicability for Check D and material defects for Check A.  
- No other trajectory data is available to refine rules for other checks.  

This skill is provisional and requires further historical data to confirm general rules for all checks.
