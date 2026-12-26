---
name: multi-select-pr02-r15
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R15**
1. **Check C (Direct Settlement Documents)**  
   - **Applicable when** `settlement_channel == "direct"`.  
   - **Evidence**: In trajectory R15, the check was inspected first (step 4) and rewarded (reward=1), aligning with the `settlement_channel: "direct"` attribute.  
   - **Observation**: The check’s applicability is tied to the `settlement_channel` attribute.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable when** `onsite_service == true`.  
   - **Evidence**: In trajectory R15, the check was inspected (step 2) and rewarded (reward=1), matching the `onsite_service: true` attribute.  
   - **Observation**: The check’s applicability depends on the `onsite_service` attribute.  

3. **Check B (Account Ownership)**  
   - **Applicable always** (no attribute dependency inferred).  
   - **Evidence**: In trajectory R15, the check was inspected first (step 1) and rewarded (reward=1), but no attribute correlation was observed.  
   - **Unresolved**: A single example cannot confirm an "always" rule. Further data is required to validate if this check is universally applicable.  

4. **Check A (Entity Identity)**  
   - **Applicable always** (no attribute dependency inferred).  
   - **Evidence**: In trajectory R15, the check was inspected (step 3) and rewarded (reward=1), but no attribute correlation was observed.  
   - **Unresolved**: Similar to Check B, this check’s applicability may not depend on any attribute, but this requires more data to confirm.  

5. **Checks D (Platform Payment Authorization) and E (Data Processing Terms)**  
   - **No evidence of applicability** in trajectory R15.  
   - **Observation**: These checks were not inspected, and their rules remain unresolved.  

---

#### **Procedure for Applying Rules**
1. **Inspect Required Checks**:  
   - Perform `inspect` on checks based on attributes:  
     - **Check C** if `settlement_channel == "direct"`.  
     - **Check F** if `onsite_service == true`.  
   - **Check B and A** are always inspected (unresolved rule).  

2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., Check B’s "account_owner_mismatch" in R15).  
   - Final decision: `approve` if no defects, otherwise `request_changes`.  

---

#### **Unresolved Cases**
- **Check B and A**: No attribute dependency observed in R15. Further examples are needed to confirm if these checks are always applicable.  
- **Checks D and E**: No data provided to infer their applicability rules.  

#### **Citations**
- Trajectory R15 (steps 1–5): Check C (step 4), Check F (step 2), Check B (step 1), and Check A (step 3) were inspected and rewarded.  
- Policy: Checks depend on at most two attributes, independent of other checks or material quality.  

This skill preserves alternative explanations and distinguishes untested possibilities (e.g., Check B’s universal applicability) from ruled-out cases (e.g., Check C’s dependency on `settlement_channel`).
