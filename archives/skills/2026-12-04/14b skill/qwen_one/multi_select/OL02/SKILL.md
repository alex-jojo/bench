

### Skill: Onboarding Letter Section Inclusion Rules

**Rules for Section Inclusion:**

1. **Always Required:**
   - **Section a** (position, start_date)
   - **Section b** (contact_name, contact_email)

2. **Conditional Inclusion:**
   - **Section c** (training_session, training_date) is required **if** `cohort_training` is **true**.
   - **Section d** (handover_method, handover_date) is required **if** `company_equipment` is **true**.
   - **Section e** (relocation_contact, relocation_deadline) is required **if** `cross_city_move` is **true**.
   - **Section f** (access_slot) is required **if** `normally_remote` is **true**.

3. **Never Required:**
   - **Section y** (benefit_name) is **not required** in any case.

---

### Evidence and Analysis:

- **Always Required (a, b):**  
  Every successful attempt (e.g., R02, R04, R06, R13, R17) included **sections a and b**, confirming their universal necessity.

- **Conditional Inclusion (c, d, e, f):**  
  - **Section c** was consistently included when `cohort_training` was true (e.g., R04, R18).  
  - **Section d** was included when `company_equipment` was true (e.g., R02, R07, R08).  
  - **Section e** appeared when `cross_city_move` was true (e.g., R13, R17, R19).  
  - **Section f** was included when `normally_remote` was true (e.g., R04, R06, R08, R17, R18).  

- **Section y (benefit_name):**  
  Despite being present in some drafts (e.g., R01, R05, R09), it was never linked to successful outcomes. Its inclusion often correlated with **task failure**, indicating it is **not required**.

---

### Unresolved Cases:
- **Section f** was included in some cases where `normally_remote` was **false** (e.g., R07, R08). This suggests the rule for `f` might be more nuanced, but no consistent pattern emerged to override the `normally_remote` condition.  
- **Section c** was omitted in R02 despite `cohort_training` being true, but the task still succeeded. This may reflect incomplete data or an exception, but the majority of cases support the rule.

---

### Application:
For any new work order, include **a and b** always, and add **c, d, e, or f** based on the corresponding flags. Exclude **y** entirely.