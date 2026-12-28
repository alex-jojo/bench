---
name: multi-select-pr05-r11
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**  
Based on the trajectory, the following checks are determined to apply to the application **P1** under specific conditions derived from the public attributes:

1. **Check D: Platform Payment Authorization**  
   - **Applicability**: Always required.  
   - **Condition**: `settlement_channel = "platform"` (from the application profile).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "consistent" (no mismatch).  

2. **Check E: Data Processing Terms**  
   - **Applicability**: Always required.  
   - **Condition**: `data_access = "personal"` (from the application profile).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "consistent" (terms present: purpose limitation, access control, deletion).  

3. **Check F: Onsite Staff Credentials**  
   - **Applicability**: Always required.  
   - **Condition**: `onsite_service = true` (from the application profile).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "consistent" (employer and qualification valid).  

4. **Check B: Account Ownership**  
   - **Applicability**: Required when `account_owner_entity_id ≠ applicant_entity_id`.  
   - **Condition**: `account_owner_entity_id = "U2"` (not a public attribute, but observed in the evidence).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "account_owner_mismatch".  

5. **Check A: Entity Identity**  
   - **Applicability**: Required when `applicant_name = credential_name`.  
   - **Condition**: `supplier_name = "S1"` (not a public attribute, but observed in the evidence).  
   - **Evidence**: The check was successfully inspected (reward 1), and the finding was "consistent".  

6. **Check C: Direct Settlement Documents**  
   - **Applicability**: Never required.  
   - **Condition**: `settlement_channel = "platform"` (not "direct").  
   - **Evidence**: The check was inspected (reward 0), and the finding was "consistent" (but no reward, indicating no applicability).  

---

#### **Unresolved Possibilities**  
- **Check B and A**: These checks rely on entity IDs (not public attributes) and are not explicitly tied to the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`). The policy states checks must depend on at most two public attributes, but these checks appear to depend on non-public data (e.g., entity IDs). This discrepancy suggests a potential policy exception or untested possibility.  

- **Check C**: The reward was 0 despite a successful inspection, indicating the check is not applicable when `settlement_channel = "platform"`. This aligns with the policy that checks depend on public attributes.  

---

#### **Final Decision**  
- **Report Decision**: `request_changes` (due to "account_owner_mismatch" in Check B).  
- **Applicable Checks**: A, B, D, E, F.  
- **Non-Applicable Check**: C.  

**Note**: The policy may require further clarification on checks B and A, as they depend on non-public attributes (entity IDs). However, the trajectory evidence confirms their applicability based on observed findings.
