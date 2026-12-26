

### Reusable Skill: Supplier Application Review Checks

**Applicable Checks and Conditions:**

1. **Check A (Entity Identity):**  
   - **Always applicable** regardless of attributes.  
   - **Purpose:** Verify applicant's name matches the credential.  
   - **Example:** In R02, check A was applied and found consistent (reward 1).

2. **Check B (Account Ownership):**  
   - **Always applicable** regardless of attributes.  
   - **Purpose:** Confirm account owner's entity ID matches the applicant's.  
   - **Example:** In R05, check B was applied and found an account owner mismatch (reward 1).

3. **Check C (Direct Settlement Documents):**  
   - **Applicable** if `settlement_channel == 'direct'`.  
   - **Purpose:** Validate direct payment documents (certificate number, issuer verification, validity).  
   - **Example:** In R03, check C was applied and found consistent (reward 0).

4. **Check D (Platform Payment Authorization):**  
   - **Applicable** if `settlement_channel == 'platform'`.  
   - **Purpose:** Confirm platform payment authorization and signature verification.  
   - **Example:** In R04, check D was applied and found consistent (reward 1).

5. **Check E (Data Processing Terms):**  
   - **Always applicable** regardless of attributes.  
   - **Purpose:** Ensure data terms (purpose limitation, access control, deletion) are present.  
   - **Example:** In R07, check E was applied and found data terms missing (reward 1).

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable** if `onsite_service == true`.  
   - **Purpose:** Verify onsite staff credentials and qualification validity.  
   - **Example:** In R01, check F was applied and found consistent (reward 1).

---

**Procedure:**

1. **Inspect All Applicable Checks:**  
   - Apply checks A, B, E always.  
   - Apply check C if `settlement_channel == 'direct'`.  
   - Apply check D if `settlement_channel == 'platform'`.  
   - Apply check F if `onsite_service == true`.

2. **Record Findings and Evidence:**  
   - For each applicable check, use the returned `finding` and `evidence_id` from the `inspect` tool.  
   - Example: If check C is applied and found consistent, include `{check_id: "C", finding: "consistent", evidence_id: "V3"}`.

3. **Determine Decision:**  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check finds a defect (e.g., mismatch, invalid qualification).  
   - **Example:** In R05, check B found an account owner mismatch, so decision is `request_changes`.

4. **Submit Report:**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Example report structure:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
         {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V1"},
         {"check_id": "E", "finding": "data_terms_missing", "evidence_id": "V3"}
       ],
       "decision": "request_changes"
     }
     ```

---

**Unresolved Cases:**  
- **Check F:** In R05, `onsite_service == false` but check F was applied and found consistent. This suggests check F may be always applicable regardless of `onsite_service`, though this contradicts the policy. Further data is needed to resolve this ambiguity.  
- **Check C/D:** In R08, `settlement_channel == 'platform'` but check C was applied and found consistent, while check D was not applied. This may indicate edge cases where checks are not consistently applied, requiring further validation.

**Key Evidence Cited:**  
- R01: Check F applied for `settlement_region=domestic`, `settlement_channel=direct`, `onsite_service=true`.  
- R05: Check B applied for `settlement_region=domestic`, `settlement_channel=direct`, `onsite_service=false`.  
- R07: Check E applied for `settlement_region=domestic`, `settlement_channel=direct`, `data_access=personal`.  
- R10: Check F applied for `settlement_region=overseas`, `settlement_channel=platform`, `onsite_service=false`.  

This skill ensures all checks are applied based on the defined attributes, with clear conditions for each check's applicability.