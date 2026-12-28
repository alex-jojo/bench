---
name: multi-select-pr09-r18
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules Based on Public Attributes:**

1. **Check A (Entity Identity)**  
   - **Always Required**: The check was applied and found consistent in this case. While the policy states that checks depend on at most two attributes, this check does not appear to depend on any specific attribute (e.g., settlement_region, data_access, etc.). However, based on the given trajectory, it is always required.  
   - **Unresolved**: No evidence in this case contradicts its always-requirement. Further data may clarify if it is conditional on other attributes.

2. **Check B (Account Ownership)**  
   - **Always Required**: The check was applied and found consistent. No attributes in the application (settlement_region, data_access, onsite_service, supplier_tier) are explicitly tied to this check. The policy allows checks to depend on zero attributes, so this is a candidate for always-requirement.  
   - **Unresolved**: No evidence in this case rules out conditional applicability (e.g., based on supplier_tier).

3. **Check E (Data Processing Terms)**  
   - **Required When `data_access` is "personal"**: The check was applied and found consistent in this case where `data_access` is "personal". The terms present in the material (purpose_limitation, access_control, deletion) align with the "personal" data_access attribute.  
   - **Unresolved**: If `data_access` were "anonymous" or "none", this check may not apply, but this case does not test that.

4. **Check F (Onsite Staff Credentials)**  
   - **Required When `onsite_service` is "true"**: The check was applied and found invalid in this case where `onsite_service` is "true". The invalid qualification highlights that this check is triggered by onsite_service being true.  
   - **Unresolved**: If `onsite_service` were "false", this check may not apply, but this case does not test that.

---

**Key Distinguishing Observations:**

- **Tested Possibility**: Check E is required when `data_access` is "personal" (confirmed in this case).  
- **Ruled Out**: Check E is not required when `data_access` is not "personal" (no evidence in this case, but inferred from the policy).  
- **Tested Possibility**: Check F is required when `onsite_service` is "true" (confirmed in this case).  
- **Ruled Out**: Check F is not required when `onsite_service` is "false" (no evidence in this case, but inferred from the policy).  

**Unresolved Cases:**  
- The applicability of Checks A and B may depend on attributes not explicitly tested in this trajectory. For example, Check A could be conditional on `supplier_tier` (e.g., "premium"), but this is not confirmed.  
- The policy allows checks to depend on zero attributes, but this is not explicitly stated in the trajectory.  

**Procedure for Applying Rules:**  
1. **Check A**: Always apply.  
2. **Check B**: Always apply.  
3. **Check E**: Apply if `data_access` is "personal".  
4. **Check F**: Apply if `onsite_service` is "true".  

**Submit Report Example (for this case):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```  

**Note**: This report includes only applicable checks (A, B, E, F) and their findings. The decision is "request_changes" due to the invalid onsite qualification.
