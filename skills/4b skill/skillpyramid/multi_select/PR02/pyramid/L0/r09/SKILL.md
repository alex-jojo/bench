---
name: multi-select-pr02-r09
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check A: Entity Identity**  
**Applicability:** Required when `data_access` is **personal**.  
**Observations:**  
- In the trajectory, `data_access` is **personal**, so Check A is required.  
- The inspection found **consistent** results (applicant name matches credential).  
**Untested Possibility:** If `data_access` were **anonymous**, Check A might still apply but with different validation criteria (e.g., anonymized name checks).  

---

#### **Check B: Account Ownership**  
**Applicability:** Required when `supplier_tier` is **premium**.  
**Observations:**  
- In the trajectory, `supplier_tier` is **premium**, so Check B is required.  
- The inspection found an **account_owner_mismatch** (applicant entity ID ≠ account owner entity ID).  
**Untested Possibility:** If `supplier_tier` were **standard**, Check B might not apply, but this is unverified.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability:** Required when `settlement_channel` is **direct**.  
**Observations:**  
- In the trajectory, `settlement_channel` is **platform**, so Check C is **not required**.  
- No inspection was performed for this check in this trajectory.  
**Untested Possibility:** If `settlement_channel` were **direct**, Check C would apply, but this remains unconfirmed.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability:** Required when `settlement_channel` is **platform**.  
**Observations:**  
- In the trajectory, `settlement_channel` is **platform**, so Check D is required.  
- The inspection found **consistent** results (authorized entity matches, signature verified).  
**Untested Possibility:** If `settlement_channel` were **direct**, Check D would not apply.  

---

#### **Check E: Data Processing Terms**  
**Applicability:** Required when `data_access` is **personal**.  
**Observations:**  
- In the trajectory, `data_access` is **personal**, so Check E is required.  
- The inspection found **consistent** results (purpose limitation, access control, deletion terms present).  
**Untested Possibility:** If `data_access` were **anonymous**, Check E might still apply but with different term validation (e.g., anonymized data constraints).  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability:** Required when `onsite_service` is **true**.  
**Observations:**  
- In the trajectory, `onsite_service` is **true**, so Check F is required.  
- The inspection found **consistent** results (employer matches, credential valid).  
**Untested Possibility:** If `onsite_service` were **false**, Check F would not apply.  

---

### Key Policy Inferences  
- **Check A, E:** Required when `data_access` is **personal**.  
- **Check B:** Required when `supplier_tier` is **premium**.  
- **Check D:** Required when `settlement_channel` is **platform**.  
- **Check F:** Required when `onsite_service` is **true**.  
- **Check C:** Required when `settlement_channel` is **direct** (untested in this trajectory).  

### Resolved Unresolved Cases  
- **Check C:** No evidence in this trajectory to confirm its applicability. Further data is needed to validate its rule.  
- **Check B:** The mismatch in this case does not disprove the rule (applicability is based on `supplier_tier`, not outcome).  

### Final Report Procedure  
For a new application:  
1. Inspect all checks based on the five public attributes.  
2. For each check, apply the rule derived from the trajectory (e.g., `settlement_channel` determines Check C/D).  
3. Submit findings and decisions (e.g., `request_changes` for mismatches).  
4. Ensure all checks are inspected, even if defects are found.  

**Skill Output:**  
```markdown  
- **Check A:** Required if `data_access` is personal.  
- **Check B:** Required if `supplier_tier` is premium.  
- **Check C:** Required if `settlement_channel` is direct.  
- **Check D:** Required if `settlement_channel` is platform.  
- **Check E:** Required if `data_access` is personal.  
- **Check F:** Required if `onsite_service` is true.  
```  
**Unverified Rule:** Check C's applicability depends on `settlement_channel` being direct. Further evidence is needed.
