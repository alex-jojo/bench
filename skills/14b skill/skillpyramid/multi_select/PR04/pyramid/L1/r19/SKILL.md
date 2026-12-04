---
name: multi-select-pr04-r19
description: |
  Provisional Skill for Supplier Application Review using attribute-based check determination
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R19)**

1. **Check E (Data processing terms)**  
   - **Observation**: In R19, `data_access: personal` triggered Check E. The inspection confirmed terms were present (`purpose_limitation`, `access_control`, `deletion`), earning a reward of 1.  
   - **Unresolved**: No evidence of exceptions (e.g., `data_access: anonymous` or `none` skipping this check).  

2. **Check A (Entity identity)**  
   - **Observation**: Applied in R19 regardless of attributes (`settlement_region: domestic`, `supplier_tier: premium`). Reward = 1.  
   - **Unresolved**: No counterexamples; unclear if dependent on attributes.  

3. **Check B (Account ownership)**  
   - **Observation**: Applied in R19 despite `onsite_service: false` and `supplier_tier: premium`. Reward = 1 (finding: `account_owner_mismatch`).  
   - **Unresolved**: No attribute correlation identified; may be mandatory regardless of attributes.  

4. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in R19 (though `settlement_channel: direct` and `settlement_region: domestic` were present).  
   - **Unresolved**: No evidence of applicability; could be conditional or omitted.  

5. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in R19 (`settlement_channel: direct`).  
   - **Unresolved**: No evidence of applicability; likely conditional on `settlement_channel`.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in R19 (`onsite_service: false`).  
   - **Unresolved**: No evidence of applicability; likely conditional on `onsite_service`.  

---

#### **Procedure for Applying Rules**  
[reuse skill: determine-check-applicability-based-on-attributes | when: determining which checks to inspect | provides: list of applicable check IDs]  
1. Use the shared skill to determine the list of applicable checks based on the application's public attributes.  
2. **Inspect applicable checks** using the `inspect` tool for each check ID returned by the shared skill.  
3. **Submit findings** for all applicable checks, including A, B, and E as in R19.  
4. If **Check E** is defective (e.g., missing terms), submit `request_changes`.  
5. Use evidence IDs from inspections (e.g., `V1` for Check A).  

#### **Report Submission**  
- Include findings for **all checks** identified as applicable by the shared skill.  
- If **any applicable check** is defective, submit `request_changes`.  
- Use evidence IDs from inspections for each check.  

#### **Unresolved Cases**  
- **Check C/D/F**: No data to confirm conditions.  
- **Check A/B**: No attributes linked; may be mandatory.  

**Cite**: Trajectory R19 (steps 1–4).
