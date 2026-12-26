---
name: multi-select-pr02-r15
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R15)
1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - Observed in R15: `settlement_channel: direct` → Check C was inspected and marked consistent.  
   - **Evidence**: Trajectory R15, step 4.

2. **Check F (Onsite staff credentials)** applies when `onsite_service` is **true**.  
   - Observed in R15: `onsite_service: true` → Check F was inspected and marked consistent.  
   - **Evidence**: Trajectory R15, step 2.

3. **Check B (Account ownership)** and **Check A (Entity identity)** were inspected in R15 but their conditions remain unresolved.  
   - **Check B** had a reward of 1, but no attribute pattern is evident from this single case (supplier_tier: premium, data_access: anonymous).  
   - **Check A** was inspected but no attribute dependency is clear (e.g., supplier_name vs credential_name).  
   - **Unresolved**: Need more examples to determine if these checks depend on attributes like `supplier_tier` or `data_access`.

4. **Check D (Platform payment authorization)** and **Check E (Data processing terms)** were not inspected in R15.  
   - **Check D** may apply when `settlement_channel` is **platform** (opposite of R15's `direct`).  
   - **Check E** may depend on `data_access` (e.g., required for `personal` or `anonymous` access).  
   - **Unresolved**: No evidence to confirm conditions for these checks in this trajectory.

#### Procedure for Applying Rules
1. **Inspect checks based on attributes**:  
   - If `settlement_channel` is **direct**, inspect **Check C**.  
   - If `onsite_service` is **true**, inspect **Check F**.  
   - For other checks (A, B, D, E), defer to additional data or inspect if attributes suggest relevance (e.g., `data_access: personal` for Check E).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C and F in R15).  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a **defective finding** (e.g., Check B's `account_owner_mismatch`), submit `request_changes`.  

#### Limitations
- **Single-example constraints**: Rules for Checks A, B, D, E are unresolved due to insufficient data.  
- **No always/never rules**: Avoid assuming universal applicability (e.g., Check A may depend on unobserved attributes).  

#### Cited Evidence
- **Trajectory R15**:  
  - Check C: step 4, reward 1.  
  - Check F: step 2, reward 1.  
  - Check B: step 1, reward 1 (but no attribute pattern).  
  - Check A: step 3, reward 1 (no attribute pattern).  

This skill preserves alternative explanations and avoids overgeneralization. Further data is needed to resolve unresolved checks.
