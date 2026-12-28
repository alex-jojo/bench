---
name: multi-select-pr02-r20
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applicable when**: The supplier's name matches the credential name (always required).  
   - **Evidence**: Consistent (reward 1).  
   - **Untested possibility**: If the supplier's name differs from the credential, but this is not observed here.  

2. **Check B (Account Ownership)**  
   - **Applicable when**: The account owner's entity ID matches the applicant's entity ID (always required).  
   - **Evidence**: Consistent (reward 1).  
   - **Untested possibility**: If the entity IDs differ, but this is not observed here.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: Settlement channel is "direct" (observed in this case).  
   - **Evidence**: Consistent (reward 1).  
   - **Untested possibility**: If the channel is "platform," this check is not required.  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: Settlement channel is "platform" (not observed here).  
   - **Evidence**: Not applicable (reward 0).  
   - **Rules out**: When settlement_channel is "direct," this check is never required.  

5. **Check E (Data Processing Terms)**  
   - **Applicable when**: Data access is "personal" (observed in this case).  
   - **Evidence**: Consistent (reward 1).  
   - **Untested possibility**: If data_access is "anonymous" or "none," this check may not apply.  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: Onsite_service is "true" (observed in this case).  
   - **Evidence**: Invalid (onsite_qualification_invalid, reward 1).  
   - **Rules out**: When onsite_service is "false," this check is not required.  

---

### **Key Inferences**  
- **Always Required**: Checks A, B, C, E are tied to fixed attributes (name match, entity ID, direct channel, personal data access).  
- **Conditional on Attributes**:  
  - Check C depends on **settlement_channel** being "direct."  
  - Check F depends on **onsite_service** being "true."  
  - Check D depends on **settlement_channel** being "platform."  
- **Untested Cases**:  
  - If a supplier has **settlement_channel = platform**, Check D would apply.  
  - If **data_access = anonymous**, Check E may not apply.  
- **Defective Findings**: Check F's invalid result (onsite_qualification_invalid) does not negate its applicability but affects the decision.  

---

### **Report Submission Procedure**  
1. **Inspect all checks** (A–F) in any order.  
2. **Include only applicable checks** based on attributes (e.g., Check D is skipped if channel is "direct").  
3. **Use findings and evidence IDs** from successful inspections (e.g., Check A: V1, Check F: V2).  
4. **Decision**:  
   - **Approve** if all checks are consistent.  
   - **Request changes** if any check is defective (e.g., Check F).  

**Example Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V2"}
  ],
  "decision": "request_changes"
}
```  

**Unresolved Cases**:  
- No evidence for Check D's applicability in this instance.  
- No data for checks involving **settlement_region** (overseas) or **supplier_tier** (premium).
