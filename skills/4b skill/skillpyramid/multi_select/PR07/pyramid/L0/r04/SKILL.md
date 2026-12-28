---
name: multi-select-pr07-r04
description: |
  Skill: Determining Applicable Checks Based on Supplier Attributes
---

### Skill: Determining Applicable Checks Based on Supplier Attributes

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applicable**: Always required.  
   - **Reason**: The check compares the applicant's name with the credential, which is a fundamental verification step regardless of attributes.  
   - **Evidence**: Inspected in trajectory `R04`, step 3, with reward 1 (consistent finding).  

2. **Check B (Account Ownership)**  
   - **Applicable**: Always required.  
   - **Reason**: The check compares the account owner's entity ID with the applicant's. While public attributes do not explicitly include entity IDs, the check is a fixed policy requirement.  
   - **Evidence**: Inspected in trajectory `R04`, step 2, with reward 1 (consistent finding).  

3. **Check D (Platform Payment Authorization)**  
   - **Applicable**: Required when `settlement_channel` is "platform".  
   - **Reason**: The check verifies platform payment authorization, which aligns with the application's `settlement_channel` of "platform".  
   - **Evidence**: Inspected in trajectory `R04`, step 2, with reward 1 (consistent finding).  

4. **Check C (Direct Settlement Documents)**  
   - **Not Applicable**: Not required when `settlement_channel` is "platform".  
   - **Reason**: The check pertains to direct payments, which are irrelevant if the channel is "platform".  

5. **Check E (Data Processing Terms)**  
   - **Not Applicable**: Not required when `data_access` is "none".  
   - **Reason**: The check involves data access controls, which are not needed if the supplier has no data access.  

6. **Check F (Onsite Staff Credentials)**  
   - **Not Applicable**: Not required when `onsite_service` is "false".  
   - **Reason**: The check applies to onsite staff, which is not needed if all services are off-site.  

---

#### **Unresolved Cases**  
- **Check B**: While the check was inspected and found consistent, the applicability is ambiguous because the check's conditions (account owner entity ID) are not tied to public attributes. The reward of 1 suggests it is required, but the policy may depend on hidden factors.  
- **Check E**: The check's applicability could depend on `data_access` being "personal" or "anonymous", but the application's `data_access` is "none", which may exempt it.  

---

#### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. **Determine applicability** based on public attributes:  
   - **Check A**: Always apply.  
   - **Check B**: Always apply.  
   - **Check D**: Apply if `settlement_channel` is "platform".  
   - **Check C, E, F**: Apply only if attributes match specific conditions (e.g., `settlement_channel` for C, `data_access` for E, `onsite_service` for F).  
3. **Submit a report** with findings and evidence IDs for all applicable checks.  
4. **Decision**: Use `approve` if all checks are consistent; use `request_changes` if any check is defective.  

---

#### **Example Report**  
For the given application (P1):  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "approve"
}
```  
**Note**: Check B was inspected but not included in the report in the trajectory, which may indicate a policy error. The skill assumes all applicable checks must be included.  

--- 

**Citations**:  
- Trajectory `R04`, step 2 (Check B): Reward 1, consistent finding.  
- Trajectory `R04`, step 2 (Check D): Reward 1, consistent finding.  
- Trajectory `R04`, step 3 (Check A): Reward 1, consistent finding.
