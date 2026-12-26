---
name: multi-select-pr02-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**
From trajectory **R08**, the following rules are established:

1. **Check C (Direct settlement documents)** applies when **settlement_channel = "direct"**.  
   - **Observation**: In R08, `settlement_channel` was "direct", and the first inspection of **C** earned reward **1** (applies).  
   - **Evidence ID**: `V1` (certificate verified).  
   - **Untested Possibility**: Whether `settlement_channel = "platform"` also triggers **C** (not observed here).

2. **Check D (Platform payment authorization)** does **not** apply when **settlement_channel = "direct"**.  
   - **Observation**: In R08, `settlement_channel` was "direct", and the first inspection of **D** earned reward **0** (does not apply).  
   - **Evidence ID**: `V4` (authorization verified, but check was inapplicable).  
   - **Untested Possibility**: Whether `settlement_channel = "platform"` would trigger **D** (not observed here).

3. **Check B (Account ownership)** applies when **account_owner_entity_id = applicant_entity_id**.  
   - **Observation**: In R08, both IDs matched (`U1`), and **B** earned reward **1** (applies).  
   - **Evidence ID**: `V2` (entity IDs matched).  
   - **Untested Possibility**: Whether mismatched IDs would still require **B** (not observed here).

4. **Check A (Entity identity)** applies regardless of **supplier_name** or **credential_name** (no direct attribute link).  
   - **Observation**: **A** was inspected and earned reward **1** (applies), but the attributes do not include `credential_name`.  
   - **Evidence ID**: `V3` (name mismatch).  
   - **Unresolved**: No attribute explicitly governs **A**; may depend on other unobserved factors.

5. **Checks E and F** (Data processing terms, Onsite staff credentials) were **uninspected** in this trajectory.  
   - **Untested Possibility**: Their applicability depends on attributes like `data_access` (for **E**) or `onsite_service` (for **F**), but no evidence is provided here.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:
   - If `settlement_channel = "direct"`, inspect **C** (required) and skip **D** (not required).  
   - If `account_owner_entity_id = applicant_entity_id`, inspect **B** (required).  
   - If `onsite_service = true`, consider **F** (untested).  
   - If `data_access = "personal"`, consider **E** (untested).  

2. **Submit report**:
   - Include only checks with reward **1** (applies) or **0** (inapplicable but inspected).  
   - If any applicable check has a **defective finding** (e.g., **A** in R08), submit `request_changes`.  

3. **Reserve 1 call** for `submit_report` after all applicable checks are inspected.  

---

#### **Unresolved Cases**
- **Check A**: No attribute explicitly ties to its applicability.  
- **Check E**: No evidence for `data_access`-dependent rules.  
- **Check F**: No evidence for `onsite_service`-dependent rules.  

**Cite**: Trajectory **R08**, steps 1–5.  

--- 

This skill preserves alternative explanations and avoids overgeneralization from single examples.
