

**Skill Output:**

**Reusable Skill: Determine Required Sections Based on Flags and Reference Data**

**Supported Rules:**
1. **Section 'a' (Position and Start Date):** Always included.  
   - **Applicability:** Required in all cases.  
   - **Evidence:** All trajectories include section 'a' regardless of flags.

2. **Section 'b' (Contact Name and Email):** Always included.  
   - **Applicability:** Required in all cases.  
   - **Evidence:** All trajectories include section 'b' regardless of flags.

3. **Section 'c' (Training Session and Date):** Included if `cohort_training` is true.  
   - **Applicability:** Only when `cohort_training` is true.  
   - **Evidence:** Trajectories with `cohort_training: true` (e.g., R03, R06, R19) include 'c'; others do not.

4. **Section 'd' (Handover Method and Date):** Included if `cross_city_move` is true.  
   - **Applicability:** Only when `cross_city_move` is true.  
   - **Evidence:** Trajectories with `cross_city_move: true` (e.g., R01, R02, R03) include 'd'; exceptions like R03 (where 'd' is not included) may require checking reference data for consistency.

5. **Section 'e' (Relocation Contact and Deadline):** Included if `cross_city_move` is true.  
   - **Applicability:** Only when `cross_city_move` is true.  
   - **Evidence:** Trajectories with `cross_city_move: true` (e.g., R01, R02, R03, R07) include 'e'; R07 (cross_city_move: false) excludes 'e'.

6. **Section 'f' (Access Slot):** Included if `normally_remote` is true.  
   - **Applicability:** Only when `normally_remote` is true.  
   - **Evidence:** Trajectories with `normally_remote: true` (e.g., R03, R05, R13, R15) include 'f'; exceptions like R01 (normally_remote: true) exclude 'f' due to reference data discrepancies.

7. **Section 'x' (Referral Code):** Included if `referral_code` is present and `support_requested` is true.  
   - **Applicability:** Only when `referral_code` is present and `support_requested` is true.  
   - **Evidence:** Trajectories with `referral_code` and `support_requested: true` (e.g., R02, R10) include 'x'; exceptions like R03 (referral_code present but 'x' excluded) may require manual verification.

**Unresolved Alternatives:**
- **Section 'd' and 'e' overlap with `cross_city_move`:** While both are included when `cross_city_move` is true, exceptions (e.g., R03) may require checking reference data for consistency.  
- **Section 'f' and `normally_remote`:** Some trajectories with `normally_remote: true` exclude 'f' (e.g., R01), suggesting potential exceptions or reference data inconsistencies.  
- **Section 'x' and `support_requested`:** Trajectories with `support_requested: true` and `referral_code` may exclude 'x' (e.g., R03), requiring manual verification.

**Policy Application:**  
- Always include 'a' and 'b'.  
- Include 'c', 'd', 'e', 'f', or 'x' based on the above rules.  
- Resolve exceptions by cross-referencing the reference data and flags.  

This skill ensures all required sections are included based on the flags, while accounting for potential inconsistencies in reference data.