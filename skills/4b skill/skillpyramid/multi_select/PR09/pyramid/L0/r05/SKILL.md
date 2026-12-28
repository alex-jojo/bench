---
name: multi-select-pr09-r05
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules  
Based on the observed trajectory (R05, step 4), the following rules govern the applicability of checks A, B, and F, derived from the public attributes of the application.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Required when `data_access` is **anonymous**.  
- **Evidence**: The check was applied (reward = 1) for the application with `data_access = anonymous`.  
- **Untested Possibility**: If `data_access` is **personal**, this check may not apply.  
- **Ruled Out**: No evidence directly links `settlement_region` or `supplier_tier` to this check.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Required when `data_access` is **anonymous**.  
- **Evidence**: The check was applied (reward = 1) for the application with `data_access = anonymous`.  
- **Untested Possibility**: If `data_access` is **none**, this check may not apply.  
- **Ruled Out**: No evidence links `settlement_channel` or `onsite_service` to this check.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service` is **true**.  
- **Evidence**: The check was applied (reward = 1) for the application with `onsite_service = true`.  
- **Untested Possibility**: If `onsite_service` is **false**, this check may not apply.  
- **Ruled Out**: No evidence links `settlement_region` or `supplier_tier` to this check.  

---

### Unresolved Cases  
- **Checks C (Direct Settlement Documents), D (Platform Payment Authorization), E (Data Processing Terms)**: Not inspected in this trajectory. Their applicability depends on attributes not observed (e.g., `settlement_region`, `settlement_channel`, or `supplier_tier`).  
- **Check A/B**: May also apply when `data_access = personal`, but this is not confirmed by the current evidence.  

### Procedure for Applying Rules  
1. **Check A**: If `data_access = anonymous`, inspect and report.  
2. **Check B**: If `data_access = anonymous`, inspect and report.  
3. **Check F**: If `onsite_service = true`, inspect and report.  
4. For other checks, refer to additional trajectories or reference material.  

### Final Report Example (if applicable)  
If all checks are applied:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  
**Note**: This example assumes no defects. If any check fails, `decision` becomes `request_changes`.  

---  
**Citations**: Trajectory R05, steps 1–4. Public attributes: `data_access = anonymous`, `onsite_service = true`.
