

### Reusable Skill: Supplier Application Review Applicability Rules

#### **Applicability Rules for Checks A–F**

1. **Check A (Entity Identity)**  
   - **Always applicable** regardless of public attributes.  
   - **Triggered** when the applicant's name matches the credential.  
   - **Reward**: 1 if consistent, 0 if defective (e.g., mismatch).  

2. **Check B (Account Ownership)**  
   - **Always applicable** regardless of public attributes.  
   - **Triggered** when the account owner's entity ID matches the applicant's.  
   - **Reward**: 1 if consistent, 0 if mismatch (e.g., `account_owner_mismatch`).  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable** when:  
     - `settlement_channel = "direct"` **and** `data_access = "none"`.  
   - **Triggered** when the document is valid and verified.  
   - **Reward**: 1 if consistent, 0 if defective (e.g., invalid certificate).  

4. **Check D (Platform Payment Authorization)**  
   - **Applicable** when:  
     - `settlement_channel = "platform"`.  
   - **Triggered** when the authorizing entity and signature are verified.  
   - **Reward**: 1 if consistent, 0 if defective (e.g., signature mismatch).  

5. **Check E (Data Processing Terms)**  
   - **Applicable** when:  
     - `data_access = "anonymous"` **or** `data_access = "personal"`.  
   - **Triggered** when terms (purpose limitation, access control, deletion) are present.  
   - **Reward**: 1 if consistent, 1 if defective (e.g., `data_terms_missing`).  

6. **Check F (Onsite Staff Credentials)**  
   - **Applicable** when:  
     - `onsite_service = true`.  
   - **Triggered** when staff credentials are valid and verified.  
   - **Reward**: 1 if consistent, 0 if defective (e.g., invalid qualification).  

---

### **Procedure for Applying the Rules**
1. **Inspect all applicable checks** based on the above rules.  
2. **Submit findings** with `check_id`, `finding`, and `evidence_id` from each inspection.  
3. **Decision**:  
   - `approve` if **all applicable checks** are consistent.  
   - `request_changes` if **any applicable check** is defective (e.g., mismatch, missing terms).  
4. **Repeat inspections** for remaining checks even after finding defects.  

---

### **Unresolved Cases**
- **Check A and B**: Outcomes depend on entity IDs (not public attributes), but applicability is always required.  
- **Check C**: Conflicting trajectories (e.g., R01: `settlement_channel = "direct"`, `data_access = "none"` → check C is applicable but not inspected).  
- **Check E**: Defective outcomes (e.g., `data_terms_missing`) may occur even when `data_access = "anonymous"` or `"personal"`.  

---

### **Example Submission for a New Application**
**Application ID**: `P1`  
**Profile**:  
- `settlement_region`: overseas  
- `settlement_channel`: platform  
- `data_access`: personal  
- `onsite_service`: true  
- `supplier_tier`: premium  

**Applicable Checks**:  
- **A**: Always applicable.  
- **D**: `settlement_channel = "platform"` → applicable.  
- **E**: `data_access = "personal"` → applicable.  
- **F**: `onsite_service = true` → applicable.  

**Report**:  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```  

**Decision**: `approve` if all checks are consistent; `request_changes` if any are defective.  

--- 

**Note**: This skill is derived from trajectories (R01–R20) and adheres to the policy of using at most two public attributes per check. Unresolved cases (e.g., Check C) are preserved for further analysis.