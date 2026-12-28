---
name: multi-select-pr05-r16
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
Based on the recorded trajectory (R16), the following checks are determined to apply under specific conditions derived from the public attributes:

1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Conditions**: Not tied to public attributes (supplier_tier, settlement_region, etc.), but the reward of 1 indicates it was validated.  
   - **Evidence**: Consistent (applicant name matches credential name).  

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Conditions**: Matches the account owner’s entity ID with the applicant’s.  
   - **Evidence**: Consistent (entity IDs match).  

3. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when **settlement_channel is "platform"**.  
   - **Conditions**: Settlement channel is "platform" (from public attributes).  
   - **Evidence**: Consistent (authorizing entity and signature verified).  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required when **onsite_service is "true"**.  
   - **Conditions**: Onsite service is "true" (from public attributes).  
   - **Evidence**: Consistent (staff employer and qualification valid).  

5. **Check E (Data Processing Terms)**  
   - **Applicability**: Not required when **data_access is "none"**.  
   - **Conditions**: Data access is "none" (from public attributes).  
   - **Evidence**: Inapplicable (reward 0, terms not validated).  

6. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Not required when **settlement_channel is "platform"**.  
   - **Conditions**: Settlement channel is "platform" (from public attributes).  
   - **Evidence**: Inapplicable (reward 0, no validation).  

---

#### **Unresolved Cases**
- **Check A**: Despite being validated (reward 1), it was not included in the report. This suggests a potential policy inconsistency (e.g., Check A is not required for premium-tier suppliers, though no explicit attribute links it to tier).  
- **Check E**: The reward of 0 indicates it may not apply when data_access is "none," but this is untested for other scenarios (e.g., data_access = "personal").  

---

#### **Policy Inference**
- **Always Required**: Checks A, B, D, F.  
- **Conditional on Attributes**:  
  - **Settlement Channel**: "Platform" → D; "Direct" → C.  
  - **Onsite Service**: "True" → F; "False" → not required.  
  - **Data Access**: "None" → E not required; "Personal" → E may apply.  

---

#### **Report Submission Procedure**
1. **Inspect all applicable checks** (A, B, D, F) based on attributes.  
2. **Include findings and evidence IDs** from successful inspections.  
3. **Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check is defective (e.g., inconsistent findings).  
4. **Do not omit checks** even if some are inconsistent (e.g., Check A in R16).  

**Example**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```  

**Note**: The trajectory’s report excluded Check A, but the skill mandates including all applicable checks. This discrepancy may reflect an untested edge case (e.g., premium-tier suppliers exempt from Check A).
