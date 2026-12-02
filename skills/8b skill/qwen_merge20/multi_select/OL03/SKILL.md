

# Onboarding Letter Section Inclusion Skill  
**Application Procedure**  
1. Begin with an empty draft.  
2. For each section, evaluate its inclusion based on the following rules.  
3. Call `write_section(section, fields)` for each required section with correct field values.  
4. Submit when the draft contains exactly one copy of every required section with all fields correct.  

---

### **Conditional Rules**  
1. **Section A (Position & Start Date)**  
   - **Always required.**  
   - *Evidence:* Included in all successful trajectories (R01–R20).  
   - *Unresolved:* No evidence of exclusion.  

2. **Section B (Contact Name & Email)**  
   - **Always required.**  
   - *Evidence:* Included in all successful trajectories (R01–R20).  
   - *Unresolved:* No evidence of exclusion.  

3. **Section C (Training Session & Date)**  
   - **Required if** `cohort_training` is **true**.  
   - *Evidence:* Included in R01, R03, R05 (when `cohort_training` = true).  
   - *Excluded:* If `cohort_training` is **false** (e.g., R05).  

4. **Section D (Handover Method & Date)**  
   - **Required if** `cross_city_move` is **true** **or** `company_equipment` is **true**.  
   - *Evidence:* Included in R01 (cross_city_move = true), R03 (company_equipment = true).  
   - *Unresolved:* Conflicting evidence suggests `cross_city_move` and `company_equipment` may both trigger this section, but no clear policy distinction.  

5. **Section E (Relocation Contact & Deadline)**  
   - **Required if** `support_requested` is **true**.  
   - *Evidence:* Included in R01, R02, R05 (when `support_requested` = true).  
   - *Unresolved:* May also depend on `cross_city_move` = true (R02), but no clear policy for combined conditions.  

6. **Section F (Access Slot)**  
   - **Required if** `normally_remote` is **true**.  
   - *Evidence:* Included in R01, R02, R05 (when `normally_remote` = true).  
   - *Excluded:* If `normally_remote` is **false**.  

7. **Section G (Company Equipment)**  
   - **Required if** `cross_city_move` is **true**.  
   - *Evidence:* Excluded in R01 (cross_city_move = false).  
   - *Unresolved:* No evidence of inclusion when `cross_city_move` = true.  

---

### **Unresolved Cases**  
1. **Section D (Handover Method & Date):**  
   - May depend on both `cross_city_move` and `company_equipment`, but no clear policy for combined conditions.  

2. **Section E (Relocation Contact & Deadline):**  
   - May require `cross_city_move` = true in addition to `support_requested` = true (R02), but no definitive rule.  

3. **Section G (Company Equipment):**  
   - No evidence of inclusion when `cross_city_move` = true.  

4. **Section C/D/E/F:**  
   - Rules may depend on combinations of up to two attributes (per policy), but evidence is incomplete for all combinations.  

---

### **Policy Compliance**  
- **Duplicates:** Only one copy of each section is allowed. Duplicates earn zero credit (e.g., R03).  
- **Field Accuracy:** Fields must match the reference data exactly. Incorrect values (e.g., R04) invalidate the section, even if the section is required.  
- **Excluded Sections:** Sections not in the final draft (e.g., R06’s "x") are explicitly excluded, earning zero reward.  

---

### **Final Notes**  
- This skill synthesizes rules from all 20 sources, prioritizing consistent patterns (e.g., A/B always required) and resolving conflicts by condition-specific evidence.  
- Unresolved cases (e.g., Section D’s dual triggers) require further testing to confirm policy boundaries.  
- Always verify field values against the reference data to avoid submission failures.