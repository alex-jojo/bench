---
name: multi-select-pr06-r02
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

**Supported Rules:**  
1. **Check A (Entity Identity):**  
   - **Applicable** when the applicant's name matches the credential name (e.g., `supplier_name == credential_name`).  
   - **Evidence:** Trajectory `R02`, step 1: `finding: "consistent"`, `reward: 1`.  

2. **Check B (Account Ownership):**  
   - **Applicable** when the applicant's entity ID matches the account owner's entity ID (e.g., `applicant_entity_id == account_owner_entity_id`).  
   - **Evidence:** Trajectory `R02`, step 6: `finding: "consistent"`, `reward: 1`.  

3. **Check D (Platform Payment Authorization):**  
   - **Applicable** when the settlement channel is **platform** (e.g., `settlement_channel == "platform"`).  
   - **Evidence:** Trajectory `R02`, step 4: `finding: "consistent"`, `reward: 1`.  

4. **Check F (Onsite Staff Credentials):**  
   - **Applicable** when onsite service is **true** (e.g., `onsite_service == true`).  
   - **Evidence:** Trajectory `R02`, step 5: `finding: "consistent"`, `reward: 1`.  

---

**Unresolved Cases:**  
- **Check C (Direct Settlement Documents):**  
  - **Not applicable** when the settlement channel is **platform** (e.g., `settlement_channel == "platform"`).  
  - **Evidence:** Trajectory `R02`, step 3: `reward: 0` (first valid inspection of check C on this application).  

- **Check E (Data Processing Terms):**  
  - **Not applicable** when data access is **none** (e.g., `data_access == "none"`).  
  - **Evidence:** Trajectory `R02`, step 2: `reward: 0` (first valid inspection of check E on this application).  

---

**Procedure for Applying Rules:**  
1. **Check A:** Compare `supplier_name` with `credential_name`.  
2. **Check B:** Compare `applicant_entity_id` with `account_owner_entity_id`.  
3. **Check D:** Check if `settlement_channel == "platform"`.  
4. **Check F:** Check if `onsite_service == true`.  

**Submit Report:**  
- Include only checks with `finding: "consistent"` and evidence IDs from successful inspections.  
- Use `decision: "approve"` if all applicable checks are consistent.  

**Example Report (for `P1`):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```  

**Note:** This skill is derived from trajectory `R02` and assumes the organization’s policy is fixed. Unresolved cases (e.g., Check C and E) may require further evidence.
