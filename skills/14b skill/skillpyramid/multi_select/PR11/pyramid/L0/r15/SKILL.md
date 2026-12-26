---
name: multi-select-pr11-r15
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R15)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `settlement_region: overseas` and `settlement_channel: direct`.  
   - **Evidence**: The mismatch in applicant name/credential was flagged, but this does not confirm the rule. Requires more data to validate.  
   - **Unresolved**: Whether this rule applies only to overseas settlements or also to domestic ones.

2. **Check B (Account ownership)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `supplier_tier: premium`.  
   - **Evidence**: Consistent entity IDs were found, but no other examples exist to confirm this dependency.  
   - **Unresolved**: Whether this applies to all tiers or only premium.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required when `settlement_channel: direct` (as in this case).  
   - **Unresolved**: No evidence to confirm this rule.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Hypothesis**: Likely required when `settlement_channel: platform`.  
   - **Unresolved**: No evidence to confirm this rule.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Likely triggered by `data_access: personal`.  
   - **Evidence**: Terms were present, but the rule may also apply to `data_access: anonymous`.  
   - **Unresolved**: Whether this applies to all data_access levels.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: Triggered by `onsite_service: true`.  
   - **Evidence**: Consistent credentials were found.  
   - **Confirmed**: This rule is likely valid.

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - Use the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks to inspect.  
   - For example:  
     - If `onsite_service: true`, inspect **Check F**.  
     - If `data_access: personal`, inspect **Check E**.  
     - If `supplier_tier: premium`, inspect **Check B**.  

2. **Submit Report**:  
   - Include only checks that were successfully inspected (with `reward=1` or `reward=0` for defective material).  
   - Use the findings and evidence IDs from each inspection.  
   - If any check has a **defective finding** (e.g., `subject_identity_mismatch`), submit `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A**: Requires more examples to confirm dependency on `settlement_region` and `settlement_channel`.  
- **Check B**: Unclear if it applies only to `supplier_tier: premium`.  
- **Check C and D**: No evidence from this trajectory; rules remain hypothetical.  
- **Check E**: Need to verify if it applies to `data_access: anonymous` as well.  

**Note**: This skill is provisional. Always validate with additional trajectories and avoid assuming rules not explicitly supported by evidence.
