---
name: multi-select-pr03-r06
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### **Established Applicability Rules**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - **Evidence**: In trajectory R06, `data_access` was `"anonymous"` and the check was required (`reward=1`). The finding indicated missing terms, confirming the check applies.  
   - **Unresolved**: Whether `data_access="none"` explicitly **excludes** this check (i.e., if `data_access="none"` makes the check inapplicable).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is `true`.  
   - **Evidence**: In trajectory R06, `onsite_service=true` and the check was required (`reward=1`).  
   - **Unresolved**: Whether this check is also required for `onsite_service=false` (e.g., if staff credentials are still needed for offsite services).

---

#### **Untested Possibilities**
- **Check A (Entity identity)**: No clear attribute dependency. Observed as required in R06, but no attributes (e.g., `supplier_name`, `credential_name`) are part of the public attributes. May be **always required** or depend on unobserved conditions.  
- **Check B (Account ownership)**: Applied in R06 but no attribute (e.g., `applicant_entity_id`, `account_owner_entity_id`) is part of the public attributes. May be **always required** or depend on unobserved conditions.  
- **Check C (Direct settlement documents)**: Not inspected in R06. Likely depends on `settlement_channel="direct"` (as in R06), but unconfirmed.  
- **Check D (Platform payment authorization)**: Not inspected in R06. Likely depends on `settlement_channel="platform"`, but unconfirmed.

---

#### **Procedure for New Applications**
1. **Inspect checks based on attributes**:  
   - If `onsite_service=true`, inspect **Check F**.  
   - If `data_access` is `"anonymous"` or `"personal"`, inspect **Check E**.  
   - For other checks (A, B, C, D), inspect **always** (unless evidence rules out their applicability).  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `decision="request_changes"` if any finding is defective (e.g., Check E missing terms).  

---

#### **Key Citations**
- **Check E**: Trajectory R06, step 2 (`data_access="anonymous"`, `reward=1`).  
- **Check F**: Trajectory R06, step 4 (`onsite_service=true`, `reward=1`).  

**Unresolved**: Conditions for checks A, B, C, D and edge cases for E/F (e.g., `data_access="none"` or `onsite_service=false`).
