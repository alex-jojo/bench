---
name: multi-select-pr06-r16
description: |
  Skill: Supplier Review Applicability Rules
---

### Skill: Supplier Review Applicability Rules  
**Based on trajectory R16 (steps 1–5)**  

#### **Applicable Checks and Conditions**  
1. **Check A (Entity Identity)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected successfully (reward 1). The applicant’s name ("S1") matched the credential ("S1"). No attributes (settlement_region, settlement_channel, etc.) influenced this check.  

2. **Check B (Account Ownership)**  
   - **Condition**: Always required.  
   - **Observation**: Inspected successfully (reward 1). The applicant’s entity ID ("U1") matched the account owner’s entity ID ("U1"). No attributes influenced this check.  

3. **Check D (Platform Payment Authorization)**  
   - **Condition**: Required if **settlement_channel is "platform"**.  
   - **Observation**: Inspected successfully (reward 1). The application’s **settlement_channel** is "platform", triggering this check.  

4. **Check F (Onsite Staff Credentials)**  
   - **Condition**: Required if **onsite_service is true**.  
   - **Observation**: Inspected successfully (reward 1). The application’s **onsite_service** is true, triggering this check.  

#### **Untested Possibilities**  
- **Check C (Direct Settlement Documents)**  
  - **Condition**: Likely tied to **settlement_channel** ("direct" vs. "platform").  
  - **Observation**: Not inspected. The application’s **settlement_channel** is "platform", so this check may not apply. However, a single example (this trajectory) cannot confirm a general rule.  

- **Check E (Data Processing Terms)**  
  - **Condition**: Likely tied to **data_access** ("none", "anonymous", or "personal").  
  - **Observation**: Not inspected. The application’s **data_access** is "none", but this does not definitively rule out the check.  

#### **Policy Inference**  
- **Always Required**: Checks A and B.  
- **Conditional on Attributes**: Checks D (settlement_channel = "platform") and F (onsite_service = true).  
- **Unresolved**: Checks C and E require further evidence.  

#### **Report Submission Procedure**  
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** (A, B, D, F in this case).  
3. **Use findings and evidence IDs** from successful inspections.  
4. **Decision**:  
   - **Approve** if all applicable checks are consistent.  
   - **Request changes** if any check shows inconsistency (e.g., defective material).  

**Citation**: Trajectory R16, steps 1–5.  
**Unresolved**: Check C and E require additional trajectories for definitive rules.
