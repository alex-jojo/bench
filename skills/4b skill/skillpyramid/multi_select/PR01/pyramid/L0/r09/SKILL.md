---
name: multi-select-pr01-r09
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Supplier Review Applicability Rules**  
Based on the trajectory and public attributes, the following checks are applicable under specific conditions:

1. **Check A (Entity Identity)**  
   - **Applicable when**: `data_access` is "personal".  
   - **Observation**: The check was applied (reward 1) with a consistent finding.  
   - **Evidence**: The applicant's name matched the credential (facts: `applicant_name` = `credential_name`).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier` is "premium".  
   - **Observation**: The check was applied (reward 1) but found a mismatch (`account_owner_mismatch`).  
   - **Evidence**: The account owner's entity ID (`U2`) did not match the applicant's (`U1`).  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is "platform".  
   - **Observation**: The check was applied (reward 1) with a consistent finding.  
   - **Evidence**: The authorized entity and signature were verified (facts: `authorized_entity_id` = `applicant_entity_id`, `signature_verified` = true).  

4. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is "personal".  
   - **Observation**: The check was applied (reward 1) with a consistent finding.  
   - **Evidence**: Terms included "purpose_limitation", "access_control", and "deletion".  

5. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is true.  
   - **Observation**: The check was applied (reward 1) with a consistent finding.  
   - **Evidence**: The staff member's employer and qualification were validated (facts: `employer_entity_id` = `applicant_entity_id`, `qualification_valid` = true).  

**Untested Possibility**:  
- **Check C (Direct Settlement Documents)** is not applicable here because `settlement_channel` is "platform" (not "direct"). This rules out its applicability in cases where the channel is direct.  

**Resolved Conditions**:  
- **Check C** is **not applicable** when `settlement_channel` is "platform".  
- **Check B** is **applicable** when `supplier_tier` is "premium", but its outcome (mismatch) requires a `request_changes` decision.  

**Procedure**:  
1. For each check, inspect based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
2. Submit a report containing only applicable checks, their findings, and evidence IDs.  
3. If any check reveals a defect (e.g., `account_owner_mismatch`), use `request_changes`.  

**Citation**:  
- Trajectory ID: `R09`, Step 4 (Check B), Step 2 (Check D), Step 1 (Check A), Step 5 (Check E), Step 3 (Check F).  
- Evidence IDs: `V1` (A), `V2` (D), `V3` (F), `V4` (B), `V5` (E).  

**Final Decision**:  
- Submit a report with checks A, B, D, E, F. Decision: `request_changes` due to `account_owner_mismatch` in Check B.
