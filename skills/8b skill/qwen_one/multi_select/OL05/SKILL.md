

### Reusable Skill for Onboarding Letter Preparation

**Supported Rules:**
1. **Always Required Sections:**
   - **Section a** (Position and Start Date): Always included.
   - **Section b** (Contact Name and Email): Always included.
   - **Section f** (Access Slot): Always included.

2. **Conditional Sections:**
   - **Section d** (Handover Method and Date): Required if `cross_city_move` is true.
   - **Section e** (Relocation Contact and Deadline): Required if `support_requested` is true.
   - **Section c** (Training Session and Date): Required if `cohort_training` is true **and** `normally_remote` is false.

**Unresolved Cases:**
- **Section c** inclusion: In R01, `cohort_training` is true and `normally_remote` is false, but section c was not written despite task success. This may indicate an exception or a missing rule.
- **Section e** inclusion: In R01, `support_requested` is true, but section e was not written. Task success suggests it may not always be required, possibly dependent on other flags.

**Evidence:**
- **Section d** and **e** are consistently included in cases where their respective flags are true (R03, R06, R07, R17).
- **Section c** is included in R04 and R08 (cohort_training true, normally_remote false) but not in R01, raising ambiguity.
- **Section f** is always included in successful cases (R01, R03, R04, R06, R07, R09, R11, R14, R16, R17).

**Conclusion:**
The skill prioritizes mandatory sections (a, b, f) and conditionally includes d, e, and c based on flags. Unresolved cases (e.g., section c in R01) require further validation.