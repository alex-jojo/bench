

# Onboarding Letter Section Inclusion Skill  
**Application Procedure:**  
1. **Always include** sections `a` (Position & Start Date) and `b` (Contact Name & Email).  
2. **Conditionally include** sections based on the following rules:  
   - **Section `c` (Training Session & Date):** Required if `cohort_training` is true.  
   - **Section `d` (Handover Method & Date):** Required if `company_equipment` is true **or** `support_requested` is true.  
   - **Section `e` (Relocation Contact & Deadline):** Required if `cross_city_move` is true **and** `support_requested` is true.  
   - **Section `f` (Access Slot):** Required if `normally_remote` is true.  
3. **Exclude** sections `x` (Referral Code) and `g` (Benefit Name) under the tested conditions (`cohort_training`, `company_equipment`, `cross_city_move`, `normally_remote`, `support_requested` all false).  
4. **Verify field accuracy** for all included sections. Incorrect field values (e.g., `access_slot` date mismatch) invalidate the draft.  
5. **Avoid duplicates**: Write each section exactly once. Duplicates result in task failure.  
6. **Submit** only after all required sections are included with correct fields.  

---

### **Conditional Rules**  
- **Always Required:**  
  - `a` (Position & Start Date)  
  - `b` (Contact Name & Email)  

- **Conditional Inclusion:**  
  - **`c` (Training):**  
    - Required if `cohort_training` is true.  
  - **`d` (Handover):**  
    - Required if `company_equipment` is true **or** `support_requested` is true.  
  - **`e` (Relocation):**  
    - Required if `cross_city_move` is true **and** `support_requested` is true.  
  - **`f` (Access Slot):**  
    - Required if `normally_remote` is true.  

- **Excluded Under Tested Conditions:**  
  - **`x` (Referral Code):** Not required when `cohort_training`, `company_equipment`, `cross_city_move`, `normally_remote`, and `support_requested` are false.  
  - **`g` (Benefit Name):** Not required in this case (no attribute combination triggers it).  

---

### **Unresolved Cases**  
1. **Section `e` (Relocation):**  
   - Unclear if `support_requested` alone (without `cross_city_move`) triggers inclusion.  
   - No evidence confirms or denies this combination.  

2. **Section `d` (Handover):**  
   - Could depend on `company_equipment` **and** `cross_city_move` (policy allows up to two attributes).  
   - No historical data confirms this.  

3. **Section `f` (Access Slot):**  
   - Might require additional attributes (e.g., `support_requested`) to confirm necessity.  
   - Policy does not explicitly link `normally_remote` to this section.  

4. **Section `g` (Benefit Name):**  
   - Could be required if `company_equipment` is true, but no evidence supports this.  

---

### **Critical Constraints**  
- **Field Accuracy:** Even if a section is required, incorrect field values (e.g., `access_slot` date) cause failure.  
- **Duplicates:** Writing a section more than once invalidates the draft.  
- **Attribute Limits:** Sections depend on up to two attributes (e.g., `cross_city_move` and `support_requested` for `e`).  

---

### **Final Notes**  
- This skill applies to the tested attributes (`cohort_training`, `company_equipment`, `cross_city_move`, `normally_remote`, `support_requested`).  
- Unresolved cases require further testing with varying attribute combinations.  
- Always verify field values against the reference sheet to ensure correctness.