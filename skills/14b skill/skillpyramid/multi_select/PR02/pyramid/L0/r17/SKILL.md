---
name: multi-select-pr02-r17
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
From trajectory **R17**, the following conditions are **established** for check applicability:

1. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Evidence**: In R17, `settlement_channel` was "platform", and the check was inspected and marked "consistent" (reward: 1).  
   - **Unresolved**: No data on whether this rule applies to other settlement_channel values (e.g., direct).

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: In R17, `onsite_service` was "true", and the check was inspected and marked "consistent" (reward: 1).  
   - **Unresolved**: No data on whether this rule applies when `onsite_service` is false.

---

#### **Unresolved Applicability Cases**
The following checks were **inspected** in R17 but their conditions are **not determined** by the available data:

3. **Check A (Entity identity)**  
   - **Observed**: Inspected and marked "consistent" (reward: 1).  
   - **Unresolved**: No public attribute explicitly tied to this check. May depend on unobserved factors (e.g., name mismatches).  

4. **Check B (Account ownership)**  
   - **Observed**: Inspected and marked "consistent" (reward: 1).  
   - **Unresolved**: No public attribute explicitly tied to this check. May depend on unobserved factors (e.g., entity ID mismatches).  

5. **Check C (Direct settlement documents)**  
   - **Observed**: Not inspected in R17.  
   - **Unresolved**: No evidence for or against its applicability. Could depend on `settlement_channel` being "direct" (hypothesis, but untested).  

6. **Check E (Data processing terms)**  
   - **Observed**: Not inspected in R17.  
   - **Unresolved**: No evidence for or against its applicability. Could depend on `data_access` being "personal" or "anonymous" (hypothesis, but untested).  

---

#### **Policy Constraints**
- **Each check depends on at most two public attributes** (per policy).  
- **Single examples do not confirm always/never rules** (e.g., Check D’s rule is provisional based on one instance).  
- **Material validity and applicability are separate** (e.g., a defective material can still earn a reward for a valid inspection).  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on public attributes**:  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
   - If `onsite_service` is **true**, inspect **Check F**.  
2. **For unresolved checks (A, B, C, E)**:  
   - Inspect them **only if** new evidence emerges (e.g., a different trajectory links them to attributes).  
3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., D and F in R17).  
   - Use findings and evidence IDs from inspections.  
   - Decide **approve** if all applicable checks are "consistent"; otherwise, **request_changes**.  

---

#### **Unresolved Cases to Investigate**
- **Check A/B**: Are they always required, or conditional on other attributes (e.g., `supplier_tier`)?  
- **Check C/E**: Do they depend on `settlement_channel` or `data_access`?  
- **Interactions**: Are multiple attributes (e.g., `settlement_channel` + `data_access`) ever combined for a check?  

**Cite**: Trajectory R17 (steps 1–5) provides the only observed evidence for D and F. Other checks remain untested.
