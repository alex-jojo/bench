---
name: multi-select-pr02-r10
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R10)
1. **Check A (Entity identity)**  
   - **Applies always** (reward = 1).  
   - **Observation**: Confirmed in R10 when `supplier_name` matched `credential_name`. No public attributes directly correlate to this check, but it was required regardless of the application's attributes.

2. **Check B (Account ownership)**  
   - **Applies always** (reward = 1).  
   - **Observation**: Confirmed in R10 when `applicant_entity_id` matched `account_owner_entity_id`. Like Check A, no public attributes were linked to its applicability in this case.

3. **Check D (Platform payment authorization)**  
   - **Applies only if `settlement_channel` is "platform"** (reward = 0 in R10, where `settlement_channel` was "direct").  
   - **Observation**: Not required in R10 due to "direct" settlement, but would apply if the channel were "platform".

4. **Check F (Onsite staff credentials)**  
   - **Applies only if `onsite_service` is true** (not applicable in R10, where `onsite_service` was false).  
   - **Observation**: No inspection was needed in R10 due to false `onsite_service`.

5. **Check C (Direct settlement documents)**  
   - **Likely applies if `settlement_channel` is "direct"** (not inspected in R10, but this is a hypothesis based on check name).  
   - **Unresolved**: No evidence in R10 to confirm or refute this rule.

6. **Check E (Data processing terms)**  
   - **Unclear dependency** (not inspected in R10).  
   - **Unresolved**: No evidence to determine conditions for applicability.

---

#### Procedure for Applying Rules
1. **Inspect all checks** that match the application's attributes:  
   - **Always inspect A and B** (no attribute conditions).  
   - **Inspect D** only if `settlement_channel` is "platform".  
   - **Inspect F** only if `onsite_service` is true.  
   - **Inspect C** if `settlement_channel` is "direct" (tentative rule).  
   - **Inspect E** if `data_access` is "personal" or "anonymous" (tentative rule, unconfirmed).

2. **Submit a report** containing:  
   - All checks with findings and evidence IDs from successful inspections.  
   - **Decision**: `approve` if all applicable checks are "consistent"; `request_changes` if any finding is "defective".

3. **Reserve one call** for `submit_report` to avoid budget exhaustion.

---

#### Unresolved Cases
- **Check C and E**: No evidence in R10 to confirm their applicability rules. Further data is needed to determine conditions (e.g., `settlement_channel` for C, `data_access` for E).  
- **Check B and A**: While they applied in R10, their universal applicability is provisional. More trajectories are required to confirm they are always required.  

**Cite**: Trajectory R10 (steps 1–4), reward annotations, and public attributes (`settlement_channel`, `onsite_service`).
