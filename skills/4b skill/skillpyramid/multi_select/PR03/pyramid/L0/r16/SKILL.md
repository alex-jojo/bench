---
name: multi-select-pr03-r16
description: |
  Skill: Supplier Review Applicability Rules
---

### Skill: Supplier Review Applicability Rules  
**Based on Trajectory R16 (Step 4)**  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Rule**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings, regardless of attributes.  
   - **Reason**: The supplier's name ("S1") matched the credential name ("S1"), and the check passed without dependency on attributes.  

2. **Check B (Account Ownership)**  
   - **Rule**: Always required.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings, regardless of attributes.  
   - **Reason**: The applicant’s entity ID ("U1") matched the account owner’s entity ID ("U1"), and the check passed without dependency on attributes.  

3. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access` is **anonymous**.  
   - **Evidence**: The check was successfully inspected (reward 1) with consistent findings.  
   - **Reason**: The application’s `data_access` was "anonymous," and the terms ("purpose_limitation," "access_control," "deletion") were present.  

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**: Not inspected in this trajectory.  
  - **Unresolved**: Whether it applies when `settlement_channel` is "platform" (as in this case).  
  - **Note**: A single example cannot confirm a general rule.  

- **Check D (Platform Payment Authorization)**: Not inspected in this trajectory.  
  - **Unresolved**: Whether it applies when `settlement_channel` is "platform."  

- **Check F (Onsite Staff Credentials)**: Not inspected in this trajectory.  
  - **Unresolved**: Whether it applies when `onsite_service` is **false** (as in this case).  

#### **Policy Constraints**  
- Each check depends on **at most two attributes** (as per the fixed policy).  
- **No attribute** (e.g., `supplier_tier`, `settlement_region`) was directly linked to any check in this trajectory.  

#### **Procedure for New Applications**  
1. **Inspect all checks** (A–F) in any order.  
2. **Submit a report** with findings and evidence IDs from successful inspections.  
3. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check is defective (e.g., inconsistent findings).  

#### **Citations**  
- **Trajectory R16, Step 1–3**: Checks A, B, and E were successfully inspected with consistent findings.  
- **Trajectory R16, Step 4**: Submit report with "approve" decision.  

**Note**: This skill is provisional and may require further validation with additional trajectories.
