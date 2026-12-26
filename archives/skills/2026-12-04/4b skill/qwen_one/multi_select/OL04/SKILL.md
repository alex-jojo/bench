

**Skill: Onboarding Letter Section Inclusion Based on Flags and Reference Data**

**Supported Rules:**
1. **Section `a` (Position & Start Date):** Always required.  
   - **Applicability:** Included in all successful cases regardless of flags.  
   - **Evidence:** All successful attempts (R02, R05, R08, R09, R15, R16, R17, R18, R19, R20) include `a`.

2. **Section `b` (Contact Name & Email):** Always required.  
   - **Applicability:** Included in all successful cases regardless of flags.  
   - **Evidence:** All successful attempts include `b`.

3. **Section `e` (Relocation Contact & Deadline):** Required when `support_requested` is `true`.  
   - **Applicability:** Included in R02, R05, R08, R09, R15, R16, R17, R18, R19, R20 (where `support_requested` is `true`). Excluded in R06, R12 (where `support_requested` is `false`).  
   - **Evidence:** R02, R05, R08, R09, R15, R16, R17, R18, R19, R20 include `e` when `support_requested` is `true`.

4. **Section `f` (Access Slot):** Always required.  
   - **Applicability:** Included in all successful cases regardless of flags.  
   - **Evidence:** All successful attempts include `f`.

5. **Section `c` (Training Session & Date):** Required when `cohort_training` is `true`.  
   - **Applicability:** Included in R02, R08, R09, R17, R18, R19, R20 (where `cohort_training` is `true`). Excluded in R05, R15 (where `cohort_training` is `false`).  
   - **Evidence:** R02, R08, R09, R17, R18, R19, R20 include `c` when `cohort_training` is `true`.

6. **Section `d` (Handover Method & Date):** Required when `cross_city_move` is `true` **and** `handover_method` is not `desk pickup`.  
   - **Applicability:** Included in R09, R15 (where `cross_city_move` is `true` and `handover_method` is `courier delivery`). Excluded in R16 (where `cross_city_move` is `true` but `handover_method` is `desk pickup`).  
   - **Evidence:** R09, R15 include `d` when `cross_city_move` is `true` and `handover_method` is not `desk pickup`.

**Unresolved Cases:**
- **Sections `x` (Referral Code) and `y` (Benefit Name):** These are included in some cases (e.g., R06, R10, R13) but not others. Their inclusion appears to depend on the presence of the fields in the reference data, not on the flags. However, the policy is fixed, so their inclusion is not strictly determined by the flags.  
  - **Citation:** R06, R10, R13 include `x` or `y`, but these are not consistently tied to any flag (e.g., `support_requested` or `cross_city_move`).

**Policy Application:**
- **Always Required:** Sections `a`, `b`, and `f`.  
- **Conditional Required:**  
  - `e` when `support_requested` is `true`.  
  - `c` when `cohort_training` is `true`.  
  - `d` when `cross_city_move` is `true` and `handover_method` is not `desk pickup`.  
- **Optional:** Sections `x` and `y` (if their fields exist in the reference data).  

**Conclusion:**  
The onboarding letter must include `a`, `b`, and `f` in all cases. Sections `c`, `e`, and `d` are included based on specific flag conditions. Sections `x` and `y` are included if their fields are present in the reference data, but their inclusion is not strictly tied to the flags. Always verify the reference data for fields like `referral_code` or `benefit_name` to determine if `x` or `y` should be included.