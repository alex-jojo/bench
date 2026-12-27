

### Reusable Skill: Supplier Application Review Checks

**Applicability Rules:**

1. **Check A (Entity Identity):**  
   - **Always applicable** (inspected in all trajectories).  
   - **Dependent on:** Applicant name matching the credential name.  
   - **Findings:** Consistent (names match) or mismatch (names differ).  

2. **Check B (Account Ownership):**  
   - **Always applicable** (inspected in all trajectories).  
   - **Dependent on:** Account owner entity ID matching the applicant's entity ID.  
   - **Findings:** Consistent (IDs match) or mismatch (IDs differ).  

3. **Check C (Direct Settlement Documents):**  
   - **Applicable if** `settlement_channel == "direct"`.  
   - **Dependent on:** Validity of direct settlement documents (e.g., certificate number, issuer verification, validity date).  
   - **Findings:** Consistent (valid documents) or invalid (e.g., invalid date).  

4. **Check D (Platform Payment Authorization):**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - **Dependent on:** Authorization entity and signature verification.  
   - **Findings:** Consistent (authorized and verified) or inconsistent (e.g., unverified signature).  

5. **Check E (Data Processing Terms):**  
   - **Applicable if** `data_access == "personal"` or `data_access == "anonymous"`.  
   - **Dependent on:** Presence of purpose limitation, access controls, and deletion terms.  
   - **Findings:** Consistent (terms present) or missing (e.g., incomplete terms).  

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable if** `onsite_service == true`.  
   - **Dependent on:** Validity of onsite staff credentials (e.g., employer match, qualification validity).  
   - **Findings:** Consistent (valid credentials) or invalid (e.g., mismatched employer).  

---

**Procedure for Submitting the Report:**

1. **Identify applicable checks** based on the application's attributes:  
   - Check A: Always apply.  
   - Check B: Always apply.  
   - Check C: Apply if `settlement_channel == "direct"`.  
   - Check D: Apply if `settlement_channel == "platform"`.  
   - Check E: Apply if `data_access == "personal"` or `"anonymous"`.  
   - Check F: Apply if `onsite_service == true`.  

2. **Inspect each applicable check** in any order.  
   - For each check, record the **finding** (e.g., consistent, mismatch, invalid) and **evidence ID** from the inspection result.  

3. **Decide the report outcome:**  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check shows a defect (e.g., mismatch, invalid, missing terms).  

4. **Include all applicable checks** in the report, even if a defect is found.  

---

**Example Application:**  
For an application with:  
- `settlement_region: domestic`,  
- `settlement_channel: platform`,  
- `data_access: anonymous`,  
- `onsite_service: true`,  
- `supplier_tier: premium`,  

**Applicable Checks:**  
- A, B, D, E, F.  
- Inspect each, collect findings, and decide based on results.  

**Report Example:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "approve"
}
```

**Unresolved Cases:**  
- Check C is not applicable if `settlement_channel != "direct"`.  
- Check E is not applicable if `data_access == "none"`.  
- Check F is not applicable if `onsite_service == false`.  

This skill ensures all checks are applied based on the application's attributes, with findings and decisions derived from the inspection results.