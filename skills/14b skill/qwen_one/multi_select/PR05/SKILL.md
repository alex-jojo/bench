

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**
Each check is required based on the following conditions:

1. **Check A (Entity identity)**  
   - **Always required** regardless of attributes.  
   - Compares the applicant's name with the credential's name.  
   - *Example*: Applied in all trajectories (e.g., R01, R02, R09, R13).

2. **Check B (Account ownership)**  
   - **Always required** regardless of attributes.  
   - Compares the account owner's entity ID with the applicant's.  
   - *Example*: Applied in all trajectories (e.g., R01, R02, R11).

3. **Check C (Direct settlement documents)**  
   - **Required if** `settlement_channel` is **direct**.  
   - Validates document number, issuer verification, and validity.  
   - *Example*: Applied in R02 (direct), R03 (direct), R10 (direct), but not in R01 (platform).

4. **Check D (Platform payment authorization)**  
   - **Required if** `settlement_channel` is **platform**.  
   - Checks the authorizing entity and signature verification.  
   - *Example*: Applied in R01 (platform), R05 (platform), R09 (platform), but not in R02 (direct).

5. **Check E (Data processing terms)**  
   - **Required if** `data_access` is **personal**.  
   - Validates purpose limitations, access controls, and deletion terms.  
   - *Example*: Applied in R02 (personal), R06 (personal), R08 (personal), but not in R04 (anonymous).

6. **Check F (Onsite staff credentials)**  
   - **Required if** `onsite_service` is **true**.  
   - Verifies staff employer and credential validity.  
   - *Example*: Applied in R05 (true), R07 (true), R19 (true), but not in R01 (false).

---

#### **Procedure for Applying Rules and Submitting the Report**
1. **Inspect all checks** that match the applicability rules for the current application's attributes.  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Collect findings and evidence IDs from successful inspections.

2. **Submit the report** using `submit_report(application_id, report)`:  
   - Include **only applicable checks** with their findings and evidence IDs.  
   - Set `decision` to:  
     - **approve** if all applicable checks are **consistent**.  
     - **request_changes** if any applicable check has a **defective finding** (e.g., `subject_identity_mismatch`, `onsite_qualification_invalid`).  

3. **Example Workflow for Application with Attributes**:  
   - `settlement_channel = direct`, `data_access = personal`, `onsite_service = true`  
   - **Required checks**: A, B, C, E, F.  
   - **Skip**: D (platform not used).  
   - Submit findings for A, B, C, E, F. If all are consistent, approve; else, request changes.

---

#### **Unresolved Cases**
- **Check A and B**: Always required, but their logic (name/entity ID matching) depends on material data, not attributes.  
- **Check E**: May also be required for `data_access = none` in some edge cases (e.g., R16: `data_access = none`, but check E was not applied). However, the data does not support this, so it is excluded.  

---

#### **Citations**
- **Check C**: R02 (direct), R03 (direct), R10 (direct).  
- **Check D**: R01 (platform), R05 (platform), R09 (platform).  
- **Check E**: R02 (personal), R06 (personal), R08 (personal).  
- **Check F**: R05 (true), R07 (true), R19 (true).  
- **Check A/B**: Applied in all trajectories (e.g., R01, R11, R13).  

This rule set ensures compliance with the organization's fixed policy and minimizes inspection calls by aligning with attribute-based triggers.