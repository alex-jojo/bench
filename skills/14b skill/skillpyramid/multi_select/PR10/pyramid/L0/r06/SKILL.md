---
name: multi-select-pr10-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R06)**

1. **Check A (Entity identity)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R06, `onsite_service: true` triggered Check A (reward = 1). The finding was a mismatch, but applicability depends only on the attribute, not the material validity.  

2. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R06, `settlement_channel: direct` triggered Check C (reward = 1).  

3. **Check D (Platform payment authorization)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Observation**: In R06, `settlement_channel: direct` resulted in reward = 0 for Check D, indicating inapplicability.  

#### **Unresolved Cases**  
- **Checks B, E, F**: No observations in R06 provide evidence for their applicability rules.  
- **Check A vs. Check F**: Both may relate to `onsite_service: true`, but Check F (Onsite staff credentials) was not inspected in R06. Further data is needed to distinguish their conditions.  

#### **Procedure for Applying Rules**  
1. **Inspect Check A** if `onsite_service: true`.  
2. **Inspect Check C** if `settlement_channel: direct`.  
3. **Skip Check D** if `settlement_channel: direct`.  
4. **For other checks (B, E, F)**: No rules inferred; require additional observations.  

#### **Report Submission**  
- Include findings from applicable checks (e.g., Check A and C in R06).  
- Use `request_changes` if any finding is defective (e.g., Check A’s `subject_identity_mismatch`).  
- Do not include checks with no evidence of applicability (e.g., Check D in R06).  

**Cited Trajectory**: R06 (steps 1–4).  
**Unresolved**: Conditions for Checks B, E, F and interactions beyond observed attributes.
