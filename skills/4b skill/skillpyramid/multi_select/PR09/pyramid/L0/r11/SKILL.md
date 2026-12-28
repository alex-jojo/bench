---
name: multi-select-pr09-r11
description: |
  Skill: Supplier Review Check Applicability Rules
---

### Skill: Supplier Review Check Applicability Rules  
**Based on the trajectory R11, the following rules are inferred for check applicability:**  

#### **Check A (Entity identity)**  
- **Applicable when**: The applicant's name matches the credential name (material-based, not attributes).  
- **Evidence**: Trajectory step 5 shows consistent findings (applicant_name: "S1", credential_name: "S1") with reward 1.  
- **Unresolved**: The policy states checks depend on attributes, but this check appears to rely on material data, not attributes.  

#### **Check B (Account ownership)**  
- **Applicable when**: The account owner's entity ID matches the applicant's entity ID (material-based).  
- **Evidence**: Trajectory step 4 shows consistent findings (applicant_entity_id: "U1", account_owner_entity_id: "U1") with reward 1.  
- **Unresolved**: No attribute (settlement_region, settlement_channel, etc.) is tied to this check.  

#### **Check C (Direct settlement documents)**  
- **Applicable when**: Settlement_channel is "direct".  
- **Evidence**: Trajectory step 1 shows consistent findings (settlement_channel: "platform") but reward 0.  
- **Unresolved**: The check was inspected but not rewarded, suggesting it is **not applicable** when settlement_channel is "platform".  

#### **Check D (Platform payment authorization)**  
- **Applicable when**: Settlement_channel is "platform".  
- **Evidence**: Trajectory step 3 shows consistent findings (settlement_channel: "platform") but reward 0.  
- **Unresolved**: The check was inspected but not rewarded, indicating it may not apply when settlement_channel is "platform".  

#### **Check E (Data processing terms)**  
- **Applicable when**: Terms_present includes "purpose_limitation", "access_control", and "deletion".  
- **Evidence**: Trajectory step 6 shows consistent findings (terms_present: ["purpose_limitation", "access_control", "deletion"]) with reward 0.  
- **Unresolved**: The check was inspected but not rewarded, suggesting it is **not applicable** when data_access is "none".  

#### **Check F (Onsite staff credentials)**  
- **Applicable when**: Onsite_service is "true".  
- **Evidence**: Trajectory step 2 shows consistent findings (onsite_service: "true") with reward 1.  
- **Unresolved**: This check is explicitly tied to the "onsite_service" attribute.  

---

### **Final Report Submission**  
**Checks applied**: A, B, F (all found consistent).  
**Decision**: `approve` (no defects detected).  
**Evidence IDs**:  
- A: `V5`  
- B: `V4`  
- F: `V2`  

**Unresolved Cases**:  
- Checks C, D, E were inspected but not rewarded, suggesting they are **not applicable** in this context.  
- Check A and B rely on material data, not attributes, conflicting with the policy's requirement that checks depend on at most two attributes.  

**Policy Note**: The fixed review policy may require checks to be based on attributes, but the trajectory shows material-based checks (A, B) are valid. Further evidence is needed to resolve attribute-based dependencies for C, D, E.
