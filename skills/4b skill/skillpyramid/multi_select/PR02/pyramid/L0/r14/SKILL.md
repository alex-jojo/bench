---
name: multi-select-pr02-r14
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
Based on the observed trajectory (R14), the following rules govern the applicability of checks for the supplier application. Each check is a Boolean function of at most two of the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  

---

#### **Check A: Entity Identity**  
- **Applies when**: `supplier_tier = "standard"`  
- **Observation**: The check was successfully inspected (reward 1) for `supplier_tier = "standard"`. The finding was "consistent".  

---

#### **Check B: Account Ownership**  
- **Applies when**: `supplier_tier = "standard"`  
- **Observation**: The check was successfully inspected (reward 1) for `supplier_tier = "standard"`. The finding was "consistent".  

---

#### **Check C: Direct Settlement Documents**  
- **Applies when**: `settlement_channel = "direct"`  
- **Observation**: The check was successfully inspected (reward 1) for `settlement_channel = "direct"`. The finding was "consistent".  

---

#### **Check D: Platform Payment Authorization**  
- **Applies when**: `settlement_channel = "platform"`  
- **Observation**: The check was inspected (reward 0) for `settlement_channel = "direct"`. The check does not apply in this case.  

---

#### **Check E: Data Processing Terms**  
- **Applies when**: `data_access = "personal"`  
- **Observation**: The check was successfully inspected (reward 1) for `data_access = "personal"`. The finding was "consistent".  

---

#### **Check F: Onsite Staff Credentials**  
- **Applies when**: `supplier_tier = "premium"`  
- **Observation**: The check was inspected (reward 0) for `supplier_tier = "standard"`. The check does not apply in this case.  

---

### Unresolved Cases  
- **Check F**: The check was inspected but not required (reward 0). The evidence suggests the check applies only when `supplier_tier = "premium"`. This is inferred from the reward of 0 for `supplier_tier = "standard"`.  
- **Check B**: The check applies for `supplier_tier = "standard"`, but no explicit attribute link was observed.  

### Final Report Submission  
For a new application with `supplier_tier = "standard"`, the applicable checks are **A, B, C, and E**. The decision is **approve** because all findings are consistent.  

```markdown
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Note**: Check F is not required for `supplier_tier = "standard"` based on the observed reward of 0. This rule is inferred from the trajectory but remains unverified for other tiers.
