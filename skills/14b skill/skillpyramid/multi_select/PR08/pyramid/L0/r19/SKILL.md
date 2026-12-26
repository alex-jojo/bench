---
name: multi-select-pr08-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Confirmed Applicability Rules
Based on **trajectory R19** (step 1–6), the following checks are confirmed to apply under specific conditions:

1. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel == "direct"`  
   - **Evidence**: In this case, `settlement_channel` was `"direct"`, and the inspection returned `reward: 1` (indicating the check was required). The check validated document details (e.g., certificate number, issuer verification).

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: Here, `onsite_service` was `true`, and the inspection returned `reward: 1`. The check failed due to invalid qualification (`qualification_valid: false`), but the applicability was confirmed.

---

#### Unresolved Applicability Cases
The following checks were inspected in this trajectory but their applicability conditions remain unresolved due to limited data:

3. **Check A (Entity identity)**  
   - **Observation**: `reward: 1` (applicable), but the check compares the applicant’s name with the credential.  
   - **Unclear dependency**: The public attributes do not include the applicant’s name or credential name. No clear link to `supplier_tier`, `settlement_region`, or other attributes.  
   - **Unresolved condition**: Requires further data to determine if this check is always required or tied to an unobserved attribute.

4. **Check B (Account ownership)**  
   - **Observation**: `reward: 1` (applicable), but the check compares the applicant’s entity ID with the account owner.  
   - **Unclear dependency**: The public attributes do not include entity IDs. No clear link to `supplier_tier` or other attributes.  
   - **Unresolved condition**: Requires further data to determine if this check is always required or tied to an unobserved attribute.

5. **Check E (Data processing terms)**  
   - **Observation**: `reward: 1` (applicable), and the check validated purpose limitations, access controls, and deletion terms.  
   - **Unclear dependency**: The application had `data_access == "anonymous"`, but the check was required. This contradicts a potential rule of `data_access == "personal"`.  
   - **Unresolved condition**: Requires further data to determine if this check is always required or tied to `data_access`.

6. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved condition**: No data to infer applicability. Likely tied to `settlement_channel == "platform"` (opposite of Check C), but this remains speculative.

---

#### Procedure for Applying Rules
1. **Inspect checks based on confirmed conditions**:  
   - Always inspect **Check C** if `settlement_channel == "direct"`.  
   - Always inspect **Check F** if `onsite_service == true`.  

2. **For unresolved checks (A, B, D, E)**:  
   - Use additional data from other trajectories to infer dependencies.  
   - If no further data is available, assume these checks may be always required (but this is not confirmed here).  

3. **Submit report**:  
   - Include only checks that were successfully inspected (with `reward: 1` or `reward: 0` from first valid inspection).  
   - If any finding is defective (e.g., `onsite_qualification_invalid` in Check F), set `decision: "request_changes"`.  

---

#### Notes
- A single trajectory cannot establish universal rules (e.g., "always required" or "never required").  
- The observed conditions in **R19** are specific to `settlement_channel == "direct"` and `onsite_service == true`.  
- Further evidence is required to resolve dependencies for Checks A, B, D, and E.
