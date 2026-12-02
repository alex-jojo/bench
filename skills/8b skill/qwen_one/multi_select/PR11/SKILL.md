

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
1. **Check A (Entity Identity)**  
   - **Always applicable**.  
   - *Rule*: The applicant's name must match the credential name.  
   - *Unresolved*: No counterexamples found. Always required.

2. **Check B (Account Ownership)**  
   - **Always applicable**.  
   - *Rule*: The applicant's entity ID must match the account owner's entity ID.  
   - *Unresolved*: No counterexamples found. Always required.

3. **Check C (Direct Settlement Documents)**  
   - **Applicable if** `settlement_channel == "direct"`.  
   - *Rule*: Requires verification of direct payment documents.  
   - *Counterexample*: R04 (channel = "platform") → not applicable.  
   - *Unresolved*: No exceptions observed.

4. **Check D (Platform Payment Authorization)**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - *Rule*: Requires platform payment authorization verification.  
   - *Counterexample*: R02 (channel = "direct") → not applicable.  
   - *Unresolved*: No exceptions observed.

5. **Check E (Data Processing Terms)**  
   - **Applicable if** `data_access != "none"` (i.e., "anonymous" or "personal").  
   - *Rule*: Ensures purpose limitations, access controls, and deletion terms are present.  
   - *Counterexample*: R01 (data_access = "none") → not applicable.  
   - *Unresolved*: No exceptions observed.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable if** `data_access != "none"` (i.e., "anonymous" or "personal").  
   - *Rule*: Verifies onsite staff qualifications if onsite service is required.  
   - *Counterexample*: R01 (data_access = "none") → not applicable.  
   - *Unresolved*: R04 (onsite_service = false, data_access = "anonymous") → applied despite onsite_service = false. *Note: This may indicate a rule dependency on data_access, not onsite_service.*

---

#### **Procedure for Applying the Rules**
1. **Determine Applicability**:  
   - **Check A and B**: Always required.  
   - **Check C**: Required if `settlement_channel == "direct"`.  
   - **Check D**: Required if `settlement_channel == "platform"`.  
   - **Check E and F**: Required if `data_access != "none"`.  

2. **Inspect Applicable Checks**:  
   - Perform inspections in any order, prioritizing checks with higher risk (e.g., E and F for data compliance).  
   - Use `inspect(application_id, check_id)` to gather evidence.  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `submit_report` with findings:  
     - `approve` if all findings are consistent.  
     - `request_changes` if any defective findings (e.g., `onsite_qualification_invalid`).  

4. **Handle Unresolved Cases**:  
   - If multiple rules apply (e.g., `settlement_channel == "direct"` and `data_access != "none"`), prioritize checks based on risk (e.g., E and F for data compliance).  
   - Retain unresolved conditions (e.g., Check F’s dependency on `data_access` vs. `onsite_service`).  

---

#### **Example Workflow for a New Application**
**Application Profile**:  
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Applicable Checks**: A, B, C, E, F.  
**Inspection Order**: A → B → C → E → F.  
**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```  

**Decision**: `request_changes` if any findings are defective (e.g., F).  

---

#### **Unresolved Cases**
- **Check F**: Applicable based on `data_access != "none"` rather than `onsite_service`.  
- **Check E and F**: Both depend on `data_access`, but their exact conditions (e.g., "anonymous" vs. "personal") may require further validation.  

This skill ensures systematic compliance checks while respecting the fixed policy and historical patterns.