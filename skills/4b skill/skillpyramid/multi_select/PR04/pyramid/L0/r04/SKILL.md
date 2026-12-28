---
name: multi-select-pr04-r04
description: |
  Provisional Skill: Applicability Rules for Supplier Review Checks
---

### Provisional Skill: Applicability Rules for Supplier Review Checks

**Checks A-F Applicability Rules**  
Based on the trajectory (R04, step 4), the following rules govern check applicability, derived from observations and rewards:

---

#### **Check B: Account Ownership**  
- **Applicable when**: `supplier_tier` is **standard** (as in this case).  
- **Observation**: Applied successfully, reward=1.  
- **Finding**: `account_owner_mismatch` (applicant_entity_id "U1" ≠ account_owner_entity_id "U2").  
- **Rule**: Check B is always required for **standard-tier suppliers**.  

---

#### **Check E: Data Processing Terms**  
- **Applicable when**: `data_access` is **anonymous** (as in this case).  
- **Observation**: Applied successfully, reward=1.  
- **Finding**: `consistent` (terms_present includes "purpose_limitation", "access_control", "deletion").  
- **Rule**: Check E is required when `data_access` is **anonymous** or **personal**.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicable when**: `settlement_channel` is **platform** (not direct).  
- **Observation**: Applied, but reward=0 (check not applicable).  
- **Finding**: `consistent` (certificate valid).  
- **Rule**: Check C is **not applicable** when `settlement_channel` is **direct**.  

---

#### **Untested Possibilities**  
- **Check C**: The trajectory rules out applicability when `settlement_channel` is **direct**. However, the check could still be required under other conditions (e.g., `settlement_region` = overseas).  
- **Check A/F**: No observations or rewards for these checks in this trajectory. Their applicability remains unresolved.  

---

#### **Resolving Ambiguities**  
- **Check B**: Always required for **standard-tier suppliers** (per this trajectory).  
- **Check E**: Required for `data_access` = **anonymous** or **personal** (per this trajectory).  
- **Check C**: Not applicable when `settlement_channel` = **direct** (per this trajectory).  

---

### Summary  
- **Applicable Checks**: B (standard-tier), E (anonymous data).  
- **Not Applicable**: C (direct settlement channel).  
- **Unresolved**: A, F, and potential conditions for C (platform channel).  

This skill is grounded in the trajectory's observations and rewards, preserving alternative explanations for untested scenarios.
