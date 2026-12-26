---
name: multi-select-pr02-r08
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Inferred Applicability Rules Based on Trajectory R08**
1. **Check A (Entity identity)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R08, `onsite_service: true` triggered Check A (reward: 1).  
   - **Unresolved**: No evidence for conditions where `onsite_service: false` would require or exclude this check.

2. **Check B (Account ownership)**  
   - **Applies when**: **Always required** (no attribute condition identified).  
   - **Observation**: Check B was applicable (reward: 1) even though `data_access: none`.  
   - **Unresolved**: No evidence for conditions where this check might be excluded. Requires further testing.

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R08, `settlement_channel: direct` triggered Check C (reward: 1).  
   - **Unresolved**: No evidence for conditions where `settlement_channel: platform` would require this check.

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In trajectory R08, `settlement_channel: direct` resulted in reward: 0, indicating inapplicability.  
   - **Unresolved**: No evidence for conditions where this check might be required when `settlement_channel: direct`.

5. **Check E (Data processing terms)**  
   - **Applies when**: **Unresolved** (no inspection in trajectory R08).  
   - **Observation**: No data available to infer conditions.  
   - **Unresolved**: Requires testing with applications where `data_access: personal` or `anonymous`.

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: Not inspected in trajectory R08, but `onsite_service: true` suggests this check might be required.  
   - **Unresolved**: No direct evidence; needs further testing.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel: direct`, inspect Check C. If `onsite_service: true`, inspect Checks A and F.  

2. **Submit report**:  
   - Include only applicable checks (based on the inferred rules) with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check A in R08 had `subject_identity_mismatch`).  

3. **Handle unresolved conditions**:  
   - For untested scenarios (e.g., Check E with `data_access: personal`), defer to further inspections or document as unresolved.  

---

#### **Key Notes**
- **No single example confirms a universal rule** (e.g., Check B’s applicability remains unbounded by attributes in this data).  
- **Material validity is separate from applicability**: A defective finding (e.g., Check A’s mismatch) does not negate the check’s requirement.  
- **Budget constraints**: Use up to 12 calls, prioritizing required checks first.  

**Cited Evidence**: Trajectory R08 (steps 1–5), reward annotations, and public attributes.
