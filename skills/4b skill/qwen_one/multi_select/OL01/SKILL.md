

**Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**

**Rules:**
1. **Section a (Position & Start Date):** Always included.  
   - **Applicability:** Always required, as position and start date are universal in all work orders.

2. **Section b (Contact Info):** Always included.  
   - **Applicability:** Always required, as contact name and email are consistently present in references.

3. **Section c (Training Session & Date):** Included if `cohort_training` is true.  
   - **Applicability:** Required when the employee attends cohort training (flags: `cohort_training: true`).

4. **Section d (Handover Method & Date):** Included if `cross_city_move` is true.  
   - **Applicability:** Required when the employee is moving to another city (flags: `cross_city_move: true`).

5. **Section e (Relocation Contact & Deadline):** Included if `support_requested` is true.  
   - **Applicability:** Required when relocation support is requested (flags: `support_requested: true`).

6. **Section f (Access Slot):** Included if `normally_remote` is true.  
   - **Applicability:** Required when the employee typically works remotely (flags: `normally_remote: true`).

7. **Section x (Referral Code):** Included if `referral_code` is present in the reference.  
   - **Applicability:** Required when a referral code is explicitly provided (e.g., `referral_code: REF-...`).

8. **Section y (Benefit Name):** Included if `benefit_name` is present in the reference.  
   - **Applicability:** Required when a benefit name (e.g., "book voucher") is specified in the reference.

**Unresolved Cases:**  
- **Section d (Handover Method):** In some cases (e.g., R01, where `cross_city_move: false`), the section is included despite the flag. This may indicate a policy exception or a data inconsistency. Further review of the reference data is needed to confirm whether handover details are always required.  
- **Section f (Access Slot):** In R04, `normally_remote: true` but the section is omitted. This could be a flag error or a policy exception. The access slot is included in most cases where the flag is true, but exceptions exist.

**Policy Application:**  
- Always include sections a and b.  
- Include sections c, d, e, f, x, y based on the flags and reference data.  
- Resolve conflicts by prioritizing the flags over reference data when there is a discrepancy (e.g., R01).  

**Example:**  
For a work order with `cohort_training: true`, `cross_city_move: true`, `support_requested: true`, and `normally_remote: true`, the required sections are **a, b, c, d, e, f, x, y**.  

**Final Note:**  
This skill ensures all required sections are included based on the flags and reference data, while resolving ambiguities by prioritizing flag-based rules over potential data inconsistencies.