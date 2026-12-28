---
name: multi-select-pr05-r20
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Check A (Entity Identity)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward 1) in the trajectory, regardless of attributes.  
- **Unresolved**: No evidence in the trajectory rules out this check being always required.  

#### **Check B (Account Ownership)**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward 1) in the trajectory, regardless of attributes.  
- **Unresolved**: No evidence in the trajectory rules out this check being always required.  

#### **Check C (Direct Settlement Documents)**  
- **Applicability**: Required if **settlement_channel is "direct"**.  
- **Evidence**: The check was applied in the trajectory (reward 1) because the application’s **settlement_channel** was "direct".  
- **Untested Possibility**: Could this check also apply when **settlement_region is "domestic"**? The trajectory does not test this.  

#### **Check D (Platform Payment Authorization)**  
- **Applicability**: Required if **settlement_channel is "platform"**.  
- **Evidence**: The check was not inspected in the trajectory (no reward). The application’s **settlement_channel** was "direct", so this rule is untested.  
- **Unresolved**: No evidence in the trajectory rules out this check being conditional on **settlement_channel**.  

#### **Check E (Data Processing Terms)**  
- **Applicability**: Required if **data_access is "personal" or "anonymous"**.  
- **Evidence**: The check was not inspected in the trajectory (no reward). The application’s **data_access** was "none", so this rule is untested.  
- **Unresolved**: No evidence in the trajectory rules out this check being conditional on **data_access**.  

#### **Check F (Onsite Staff Credentials)**  
- **Applicability**: Required if **onsite_service is "true"**.  
- **Evidence**: The check was not inspected in the trajectory (no reward). The application’s **onsite_service** was "false", so this rule is untested.  
- **Unresolved**: No evidence in the trajectory rules out this check being conditional on **onsite_service**.  

---

### Key Inferences  
- **Always Required Checks**: A and B are explicitly applied in the trajectory, regardless of attributes.  
- **Conditional Checks**: C, D, E, and F depend on specific attributes (settlement_channel, data_access, onsite_service).  
- **Unresolved Cases**: The trajectory does not test checks D, E, and F, so their applicability remains unconfirmed.  

### Procedure for Applying Rules  
1. **Inspect all checks** in any order.  
2. For **Check C**: If **settlement_channel is "direct"**, inspect and submit findings.  
3. For **Checks D, E, F**: Inspect based on their respective attributes (platform, data_access, onsite_service).  
4. **Always inspect A and B** regardless of attributes.  
5. Submit a report with findings for all applicable checks, using evidence IDs from successful inspections.  

### Final Report Example (for the given trajectory):  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  
**Decision**: `approve` (no defects found in inspected checks).  

**Note**: Uninspected checks (D, E, F) are not included in the report unless their conditions are met.
