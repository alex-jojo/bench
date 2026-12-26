

### Reusable Skill: Supplier Application Review Checks

**Applicability Rules:**

1. **Check A (Entity Identity):**  
   - **Always required.**  
   - **Rule:** Compare the applicant's name with the name on the credential.  
   - **Triggered in all trajectories.**  
   - **Evidence:** Consistent or mismatch in all cases (e.g., R01: consistent, R03: subject_identity_mismatch).  

2. **Check B (Account Ownership):**  
   - **Always required.**  
   - **Rule:** Compare the account owner's entity ID with the applicant's.  
   - **Triggered in all trajectories.**  
   - **Evidence:** Consistent or mismatch (e.g., R01: consistent, R06: account_owner_mismatch).  

3. **Check C (Direct Settlement Documents):**  
   - **Always required.**  
   - **Rule:** Validate direct settlement documents (certificate number, issuer verification, validity).  
   - **Triggered in all trajectories.**  
   - **Evidence:** Consistent in all cases (e.g., R01: consistent, R03: consistent).  

4. **Check D (Platform Payment Authorization):**  
   - **Always required.**  
   - **Rule:** Validate platform payment authorization (authorizing entity, signature verification).  
   - **Triggered in all trajectories.**  
   - **Evidence:** Consistent in most cases (e.g., R02: consistent, R07: consistent).  

5. **Check E (Data Processing Terms):**  
   - **Always required.**  
   - **Rule:** Ensure data processing terms (purpose limitations, access controls, deletion) are present.  
   - **Triggered in all trajectories.**  
   - **Evidence:** Consistent in most cases (e.g., R02: consistent, R03: consistent).  

6. **Check F (Onsite Staff Credentials):**  
   - **Always required.**  
   - **Rule:** Verify onsite staff credentials (employer, qualification validity).  
   - **Triggered in all trajectories.**  
   - **Evidence:** Consistent or invalid (e.g., R01: onsite_qualification_invalid, R03: consistent).  

**Procedure for Submitting the Report:**  
- **Step 1:** Inspect all six checks (A–F) in any order.  
- **Step 2:** For each check, record the finding (e.g., "consistent" or "onsite_qualification_invalid") and evidence ID.  
- **Step 3:** If any check finds a defect (e.g., "subject_identity_mismatch"), submit a `request_changes` decision. Otherwise, approve.  
- **Step 4:** Ensure all checks are included in the report, even if a defect is found.  

**Example Report (for R01):**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```

**Unresolved Cases:**  
- No trajectories show checks being skipped based on attributes. All checks are consistently applied.  
- The policy is fixed: all checks are always required, regardless of public attributes (e.g., settlement_region, data_access).  

**Key Insight:**  
All checks (A–F) are **always required** and **independent of the public attributes**. The applicability is not dependent on any of the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier). This is supported by all trajectories, where each check was inspected and applied in every scenario.