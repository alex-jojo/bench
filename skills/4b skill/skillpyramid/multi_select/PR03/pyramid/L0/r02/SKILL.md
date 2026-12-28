---
name: multi-select-pr03-r02
description: |
  Provisional Skill: Applicability Rules for Supplier Review Checks
---

### Provisional Skill: Applicability Rules for Supplier Review Checks

#### **Check A: Entity Identity**  
**Applicable if:** `supplier_tier` is **standard**.  
**Evidence:** In the trajectory, check A was applicable (reward 1) when the supplier_tier was **standard**. The finding was consistent, indicating the applicant's name matched the credential.  

#### **Check B: Account Ownership**  
**Applicable if:** `supplier_tier` is **standard**.  
**Evidence:** Check B was applicable (reward 1) when the supplier_tier was **standard**, despite a mismatch in entity IDs. The finding was "account_owner_mismatch," which is a defect but does not invalidate the check's applicability.  

#### **Check C: Direct Settlement Documents**  
**Not applicable if:** `settlement_channel` is **platform**.  
**Evidence:** Check C was not applicable (reward 0) when `settlement_channel` was **platform**. The finding was consistent, but the check was not required.  

#### **Check D: Platform Payment Authorization**  
**Applicable if:** `settlement_channel` is **platform**.  
**Evidence:** Check D was applicable (reward 1) when `settlement_channel` was **platform**. The finding was consistent, confirming authorization.  

#### **Check E: Data Processing Terms**  
**Applicable if:** `data_access` is **anonymous** **and** `supplier_tier` is **standard**.  
**Evidence:** Check E was applicable (reward 1) when `data_access` was **anonymous** and `supplier_tier` was **standard**. The terms were confirmed to be present.  

#### **Check F: Onsite Staff Credentials**  
**Not applicable if:** `onsite_service` is **false**.  
**Evidence:** Check F was not applicable (reward 0) when `onsite_service` was **false**. The finding was consistent, but the check was not required.  

---

### Unresolved Cases  
- **Check C and F:** The rules are derived from the current trajectory, but their applicability in other scenarios (e.g., `settlement_channel` is direct or `onsite_service` is true) remains untested.  
- **Check B:** The applicability depends on `supplier_tier`, but the policy for premium tiers is not observed in this trajectory.  

### Policy Summary  
Each check is determined by **at most two public attributes**. The rules are grounded in the observed trajectory (R02, step 6–7) and align with the fixed review policy.  

### Submit Report Procedure  
1. **Inspect all applicable checks** based on the derived rules.  
2. **Include findings and evidence IDs** from successful inspections.  
3. **Decide "request_changes"** if any check reveals a defect (e.g., check B's mismatch).  
4. **Exclude untested checks** (e.g., check C for `settlement_channel` = direct).  

**Example:** For a supplier with `settlement_channel` = platform and `supplier_tier` = standard, **check D** and **E** are required. For `onsite_service` = false, **check F** is not required.  

**Citation:** Trajectory R02, steps 1–7.
