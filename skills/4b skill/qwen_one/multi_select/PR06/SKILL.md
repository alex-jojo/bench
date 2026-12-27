

### Reusable Skill: Supplier Application Review Rules

#### **Applicability Rules for Each Check**

1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Condition**: Always applicable regardless of public attributes.  
   - **Outcome**: Compares the applicant's name with the credential name.  
   - **Example**: In R01, the names match (consistent); in R03, names mismatch (subject identity mismatch).  

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Condition**: Always applicable regardless of public attributes.  
   - **Outcome**: Compares the applicant's entity ID with the account owner's entity ID.  
   - **Example**: In R01, IDs match (consistent); in R06, IDs mismatch (account owner mismatch).  

3. **Check C (Direct Settlement Documents)**  
   - **Always required**.  
   - **Condition**: Always applicable regardless of public attributes.  
   - **Outcome**: Validates document number, issuer verification, and validity.  
   - **Example**: In R01, document is valid (consistent); in R03, document is valid (consistent).  

4. **Check D (Platform Payment Authorization)**  
   - **Required when** `settlement_channel` is **platform**.  
   - **Condition**: Only applicable if the settlement channel is **platform**.  
   - **Outcome**: Validates platform authorization and signature verification.  
   - **Example**: In R02 (platform channel), Check D is applied (consistent); in R01 (direct channel), Check D is not applied.  

5. **Check E (Data Processing Terms)**  
   - **Always required**.  
   - **Condition**: Always applicable regardless of public attributes.  
   - **Outcome**: Ensures terms for purpose limitation, access control, and deletion are present.  
   - **Example**: In R02, terms are present (consistent); in R03, terms are present (consistent).  

6. **Check F (Onsite Staff Credentials)**  
   - **Always required**.  
   - **Condition**: Always applicable regardless of public attributes.  
   - **Outcome**: Validates onsite staff credentials and qualification validity.  
   - **Example**: In R01 (onsite service true), credentials are invalid (onsite_qualification_invalid); in R03 (onsite service false), credentials are valid (consistent).  

---

#### **Procedure for Applying the Rules**

1. **Inspect All Checks**  
   - **Check A, B, C, E, F** are always required.  
   - **Check D** is only required if `settlement_channel` is **platform**.  

2. **Submit Report**  
   - Include **all applicable checks** (based on the above rules).  
   - Use the **findings and evidence IDs** from the inspection results.  
   - **Decision**:  
     - **Approve** if all checks are consistent.  
     - **Request Changes** if any check finds a defect (e.g., mismatch, invalid credential).  

3. **Handle Edge Cases**  
   - **Unresolved Cases**: If a check is not applied (e.g., Check D when channel is direct), ensure the report does not include it.  
   - **Material Defects**: Even if a check is defective, continue inspecting all applicable checks.  

---

#### **Example Report (Based on R01)**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```

---

#### **Key Observations**  
- **Check D** is conditional on `settlement_channel`.  
- **Check F** is always required, but its outcome depends on `onsite_service` and credential validity.  
- **Check E** is always required, but its outcome is tied to the presence of data processing terms.  

This skill ensures all checks are applied according to the fixed policy, leveraging public attributes to determine applicability.