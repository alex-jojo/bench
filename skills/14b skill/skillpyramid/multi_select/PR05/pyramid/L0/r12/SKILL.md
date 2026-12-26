---
name: multi-select-pr05-r12
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R12**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R12, `settlement_channel` was **platform**, and the first inspection of Check C returned **reward 0** (inapplicable). This suggests the check is **not required** for platform settlements.  
   - **Evidence**: Step 4, reward 0.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R12, `settlement_channel` was **platform**, and the first inspection of Check D returned **reward 1** (applicable).  
   - **Evidence**: Step 5, reward 1.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R12, `data_access` was **personal**, and the first inspection of Check E returned **reward 1** (applicable).  
   - **Evidence**: Step 1, reward 1.

#### **Unresolved Cases (No Evidence from R12)**
- **Check A (Entity identity)**: No attribute dependency is evident. The check was applicable (reward 1) in R12, but this may be independent of the public attributes (no name or ID attributes are part of the public facts).  
- **Check B (Account ownership)**: Similarly, the check was applicable (reward 1), but no public attributes (e.g., entity IDs) are provided to infer a rule.  
- **Check F (Onsite staff credentials)**: Not inspected in R12. The application had `onsite_service: false`, but this does not confirm whether the check is required only when `onsite_service: true` (or never).

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - For **Check C**, inspect only if `settlement_channel` is **direct**.  
   - For **Check D**, inspect only if `settlement_channel` is **platform**.  
   - For **Check E**, inspect only if `data_access` is **personal**.  
2. **For unresolved checks (A, B, F)**:  
   - If additional data (e.g., entity IDs, onsite_service status) is available in future applications, inspect them. Otherwise, treat them as **always required** (tentative assumption, but note this is unresolved).  
3. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` only if all applicable checks are **consistent**; otherwise, use `request_changes`.

#### **Caveats**
- A single example (R12) cannot confirm **always/never** rules for A, B, or F.  
- Check C and D are mutually exclusive based on `settlement_channel`.  
- Check E is tied to `data_access: personal`, but further testing is needed to confirm if it applies to **anonymous** or **none** access levels.  

**Trajectory Reference**: R12, steps 1–5 (rewards and evidence IDs for checks C, D, E).
