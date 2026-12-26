---
name: multi-select-pr12-r15
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Applicability Rules (Derived from Trajectory R15)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R15, `onsite_service: true` triggered inspection of Check F, which found a defect (`onsite_qualification_invalid`).  
   - **Untested Possibility**: Whether `onsite_service: false` would rule out Check F.  
   - **Evidence**: Step 1, R15: `onsite_service: true` → Check F required.

2. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R15, `data_access: anonymous` triggered Check E, which passed (`consistent`).  
   - **Untested Possibility**: Whether `data_access: none` would rule out Check E.  
   - **Evidence**: Step 2, R15: `data_access: anonymous` → Check E required.

3. **Check A (Entity Identity)**  
   - **Applies when**: Always required (no attributes tested).  
   - **Observation**: In R15, Check A was required regardless of attributes (`data_access: anonymous`).  
   - **Untested Possibility**: Whether `data_access: none` would rule out Check A.  
   - **Evidence**: Step 3, R15: Check A required with no attribute dependency inferred.

4. **Check B (Account Ownership)**  
   - **Applies when**: Always required (no attributes tested).  
   - **Observation**: In R15, Check B was required regardless of attributes (`data_access: anonymous`).  
   - **Untested Possibility**: Whether `data_access: none` would rule out Check B.  
   - **Evidence**: Step 4, R15: Check B required with no attribute dependency inferred.

5. **Checks C (Direct Settlement Documents) and D (Platform Payment Authorization)**  
   - **No evidence** in R15.  
   - **Untested Possibility**: Conditions for C and D remain unresolved.  
   - **Evidence**: Not inspected in R15; no rule inferred.

---

#### **Procedure for Applying Rules**

1. **Inspect Checks Based on Attributes**:  
   - For **Check F**, inspect if `onsite_service: true`.  
   - For **Check E**, inspect if `data_access ≠ "none"`.  
   - For **Checks A and B**, inspect always (no attribute dependency observed).  
   - For **Checks C and D**, no rule derived from R15; skip unless new evidence emerges.

2. **Submit Report**:  
   - Include findings and evidence IDs from all applicable checks.  
   - If any finding is defective (e.g., Check F in R15), set `decision: request_changes`.  
   - Example: In R15, Check F failed → `request_changes` was submitted.

3. **Reserve Final Call**:  
   - Ensure all applicable checks are included even if a defect is found (as in R15).

---

#### **Key Notes**
- **No single example confirms universal rules** (e.g., Check A/B might depend on untested attributes).  
- **Check C/D rules** require further data.  
- **Material defects** (e.g., invalid credentials) can still earn process rewards (as in R15, Check F).  
- **Uninspected checks** (C/D) are unobserved; do not assume inapplicability.  

**Cited Evidence**: Trajectory R15, Steps 1–5.
