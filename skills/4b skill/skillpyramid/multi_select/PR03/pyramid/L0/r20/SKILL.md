---
name: multi-select-pr03-r20
description: |
  Skill: Determining Applicable Checks Based on Supplier Attributes and Observations
---

### Skill: Determining Applicable Checks Based on Supplier Attributes and Observations

#### **Applicability Rules**
1. **Check A (Entity Identity)**  
   - **Applicable if**: The applicant's name matches the credential's name.  
   - **Evidence**: The supplier's name (`S1`) matched the credential's name (`S1`) in the trajectory.  
   - **Public Attributes**: Not directly tied to the five defined attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Note**: This check may depend on internal data (e.g., name fields) not explicitly tied to the public attributes, but the policy requires checks to depend on at most two public attributes. This case highlights an unresolved ambiguity.

2. **Check B (Account Ownership)**  
   - **Applicable if**: The account owner's entity ID does not match the applicant's entity ID.  
   - **Evidence**: A mismatch was found (`U1` vs. `U2`) in the trajectory.  
   - **Public Attributes**: Not directly tied to the five defined attributes.  
   - **Note**: This check may depend on entity IDs not explicitly tied to the public attributes, conflicting with the policy's requirement for checks to depend on public attributes.

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable if**: The staff's employer matches the applicant's entity ID and the credential is valid.  
   - **Evidence**: Consistent results (`U1` employer, valid credential) in the trajectory.  
   - **Public Attributes**: Tied to `onsite_service` (true) and staff employer (not a public attribute).  
   - **Note**: This check may depend on staff employer data, which is not a public attribute, conflicting with the policy.

#### **Unresolved Cases**
- **Check A**: The applicability depends on name fields (not public attributes), which may violate the policy.  
- **Check B**: The applicability depends on entity IDs (not public attributes), conflicting with the policy.  
- **Check F**: The applicability depends on staff employer data (not a public attribute), conflicting with the policy.  

#### **Tested Possibilities**
- **Check C (Direct Settlement Documents)**: Not inspected in the trajectory.  
- **Check D (Platform Payment Authorization)**: Not inspected in the trajectory.  
- **Check E (Data Processing Terms)**: Not inspected in the trajectory.  

#### **Policy Compliance**
- The trajectory demonstrates that checks may depend on non-public attributes, which contradicts the policy's requirement for checks to depend on at most two of the five public attributes. This suggests a possible inconsistency in the policy or the trajectory's design.  

#### **Final Report Procedure**
For a new application, inspect all checks (A–F) in any order. Use the following rules:  
- **Check A**: Apply if the applicant's name matches the credential's name.  
- **Check B**: Apply if the account owner's entity ID does not match the applicant's.  
- **Check F**: Apply if the staff's employer matches the applicant's entity ID and the credential is valid.  
- **Other checks (C, D, E)**: Apply based on the five public attributes (e.g., settlement_region, data_access, etc.) as per the policy.  

**Decision**: If any check finds a defect (e.g., Check B), submit a `request_changes` report. Otherwise, approve.  

**Note**: The trajectory's findings highlight potential conflicts between the policy and the checks' dependencies, requiring further clarification.
