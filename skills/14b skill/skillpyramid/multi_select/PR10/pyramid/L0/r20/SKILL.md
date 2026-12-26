---
name: multi-select-pr10-r20
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### **Established Rules**
- **Check F (Onsite Staff Credentials)** is applicable **if `onsite_service` is true**.  
  - **Evidence**: In trajectory R20, `onsite_service` was `true`, and the check was performed. The finding was "consistent" with valid credentials.  
  - **Observation**: The check was triggered by the `onsite_service` attribute, which directly correlates with the requirement for onsite staff verification.

#### **Unresolved Cases**
- **Checks A (Entity Identity), B (Account Ownership), C (Direct Settlement Documents), D (Platform Payment Authorization), E (Data Processing Terms)**:  
  - **No clear attribute dependency** is established from the provided trajectory.  
  - **Check A** was performed in R20, but the trigger (e.g., presence of `supplier_name`, `data_access`, or other attributes) is unclear.  
  - **Check B** was also performed, but the application lacks an `account_owner_entity_id` in the public attributes, yet the check was valid.  
  - **Checks C, D, E** were not inspected in this trajectory, so their conditions remain unknown.  

#### **Untested Possibilities**
- **Check C** might be required when `settlement_channel` is `direct` (not `platform` as in R20).  
- **Check D** might be required when `settlement_channel` is `platform` (as in R20).  
- **Check E** might be required when `data_access` is `personal` or `anonymous` (not `none` as in R20).  

#### **Policy Constraints**
- Each check depends on **at most two attributes**.  
- **No attribute** (e.g., `supplier_tier`, `settlement_region`) was explicitly linked to checks A, B, C, D, or E in this trajectory.  
- **No rule** can be generalized from a single example (e.g., R20).  

#### **Procedure for Future Applications**
1. **Inspect Check F** if `onsite_service` is `true`.  
2. **Inspect Checks A and B** if there is ambiguity about entity identity or account ownership (e.g., mismatched names or entity IDs).  
3. **For other checks**, defer to additional evidence or repeat inspections if attributes like `settlement_channel` or `data_access` change.  
4. **Submit a report** with only applicable checks and their findings. Use `approve` if all findings are consistent; otherwise, `request_changes`.  

#### **Caveats**
- **R20** does not confirm or refute rules for checks A, B, C, D, or E.  
- **No attribute** in the public definitions (e.g., `supplier_tier`, `settlement_region`) was shown to influence checks A, B, C, or D in this case.  
- **Multiple attributes** may still be relevant for unresolved checks, but they cannot be determined from this single trajectory.  

**Trajectory Reference**: R20 (steps 1–4).
