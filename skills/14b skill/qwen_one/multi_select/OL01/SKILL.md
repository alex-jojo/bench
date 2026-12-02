

### Reusable Skill for Onboarding Letter Preparation

#### **Supported Rules**
1. **Sections `a` and `b` are always required**  
   - **Section `a`** (position and start_date) and **Section `b`** (contact details) are included in **every successful case** (e.g., R07, R08, R12). These are **unconditionally required** regardless of flags.

2. **Section `c` is required if `cohort_training` is true**  
   - When `cohort_training` is true, **Section `c`** (training session and date) is included (e.g., R03, R04, R07).  
   - **Counterexample**: When `cohort_training` is false (e.g., R01, R02), `c` is omitted.

3. **Section `d` is required if `company_equipment` is true**  
   - **Section `d`** (handover method and date) is included only when `company_equipment` is true (e.g., R01, R17, R12).  
   - **Counterexample**: When `company_equipment` is false (e.g., R02, R14), `d` is omitted.

4. **Section `e` is required if `cross_city_move` is true**  
   - **Section `e`** (relocation contact and deadline) is included only when `cross_city_move` is true (e.g., R07, R10, R12).  
   - **Counterexample**: When `cross_city_move` is false (e.g., R01, R14), `e` is omitted.

---

#### **Unresolved Alternatives**
- **Section `f` (access_slot)**:  
  - **Inclusion patterns**: Appears in many successful cases when `support_requested` is true (e.g., R07, R08, R10) or `normally_remote` is true (e.g., R11). However, **counterexamples** exist:  
    - **R12**: `support_requested` is true, but `f` is omitted, and the task succeeds.  
    - **R01**: `normally_remote` is true, but `f` is omitted, and the task fails.  
  - **Conclusion**: No definitive rule is established. Inclusion of `f` may depend on additional context (e.g., presence of `access_slot` in the reference) or may be optional. Further data is needed to resolve this ambiguity.

- **Sections `x` (referral_code) and `y` (benefit_name)**:  
  - These sections are **never required** in successful cases (e.g., R07, R12). Including them (e.g., R02, R18) leads to failure, suggesting they are **excluded by default**.

---

#### **Application Guidelines**
- **Always include** sections `a` and `b`.  
- **Conditionally include** sections `c`, `d`, and `e` based on the flags `cohort_training`, `company_equipment`, and `cross_city_move`, respectively.  
- **Section `f`**: Include if `support_requested` or `normally_remote` is true, but **verify field values** (e.g., correct `access_slot` date).  
- **Exclude** sections `x`, `y`, and any other non-core sections unless explicitly required by reference data.  

This skill balances the observed patterns and unresolved ambiguities, ensuring compliance with the policy while acknowledging gaps in the data.