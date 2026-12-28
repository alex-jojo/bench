---
name: multi-select-pr05-r01
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Based on Public Attributes**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observation**: The check was applied and found consistent (applicant name "S1" matched credential name "S1"). No public attribute directly ties to this check, but the policy mandates checks are based on at most two attributes. Since the check was applied in this case, it is inferred to be always required.  

2. **Check B (Account Ownership)**  
   - **Applicability**: Required when `supplier_tier` is **premium**.  
   - **Observation**: The check was applied and found consistent (entity IDs matched). The application's `supplier_tier` was "premium", and the check passed. This suggests the rule is triggered by the tier.  

3. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Observation**: The check was applied and found consistent (signature verified). The application's `settlement_channel` was "platform", confirming the rule.  

4. **Check C (Direct Settlement Documents), E (Data Processing Terms), F (Onsite Staff Credentials)**  
   - **Applicability**: Not determined from this trajectory.  
   - **Observation**: These checks were not applied or inspected in this episode. No evidence rules out or confirms their applicability based on the provided data.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Untested**:  
  - **Check C**: May depend on `settlement_region` (overseas) or `settlement_channel` (platform). No evidence in this episode confirms or denies its applicability.  
  - **Check E**: Could relate to `data_access` (none) or `supplier_tier` (premium). No inspection data is available.  
  - **Check F**: May depend on `onsite_service` (false) or `supplier_tier` (premium). No evidence is provided.  

- **Ruled-Out**:  
  - **Check A**: Not ruled out, but its applicability is not tied to any public attribute (e.g., `supplier_name` vs. `data_access`).  
  - **Check B**: Not ruled out, but its applicability is tied to `supplier_tier` (premium).  

---

#### **Key Policy Inferences**
- **Check D** is explicitly required when `settlement_channel` is **platform**.  
- **Check B** is explicitly required when `supplier_tier` is **premium**.  
- **Check A** is always required, though its exact public attribute dependency remains unresolved.  
- Other checks (C, E, F) require further evidence from additional trajectories.  

---

#### **Procedure for Applying Rules**
1. **For Check A**: Always include in the report.  
2. **For Check B**: Include if `supplier_tier` is **premium**.  
3. **For Check D**: Include if `settlement_channel` is **platform**.  
4. **For Other Checks (C, E, F)**: Inspect only if additional trajectories confirm their applicability.  

#### **Example Report for This Application**
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  
**Note**: This report includes only checks confirmed by the trajectory. Unresolved checks (C, E, F) are not included.  

**Unresolved Cases**:  
- Check C, E, F require further data to determine applicability.  
- Check A's dependency on public attributes remains unclear.  

This skill is based on the provided trajectory and the fixed policy, with unresolved conditions noted.
