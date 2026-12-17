

### Reusable Skill: Onboarding Section Selection Rules

**Supported Rules:**

1. **Always add section a (Appointment)**  
   - *Applicability:* Mandatory in all cases.  
   - *Evidence:* Present in every historical episode (R01–R20).  

2. **Add section f (Remote access)**  
   - *Applicability:* If `normally_remote` is true.  
   - *Evidence:* Added in R03 (normally_remote = true), R05 (normally_remote = false, but added), R07 (normally_remote = false, added).  
   - *Unresolved:* Conflicting cases where `normally_remote` is false but section f is added (e.g., R05, R07).  

3. **Add section y (Anniversary benefit)**  
   - *Applicability:* If `support_requested` is true.  
   - *Evidence:* Added in R03 (support_requested = true), R09 (support_requested = true), R10 (support_requested = true).  
   - *Unresolved:* R05 (support_requested = true, but not added).  

4. **Add section x (Referral award)**  
   - *Applicability:* If `support_requested` is true or `cross_city_move` is true.  
   - *Evidence:* Added in R01 (cross_city_move = true), R04 (support_requested = false, but added), R10 (support_requested = true).  
   - *Unresolved:* Conflicting cases (e.g., R04 where `support_requested` is false but x is added).  

5. **Add section d (Equipment handover)**  
   - *Applicability:* If `company_equipment` is true.  
   - *Evidence:* Added in R02 (company_equipment = true), R04 (company_equipment = true), R06 (company_equipment = false, but added).  
   - *Unresolved:* Conflicting cases (e.g., R06 where `company_equipment` is false but d is added).  

6. **Add section e (Relocation support)**  
   - *Applicability:* If `cross_city_move` is true and `support_requested` is false.  
   - *Evidence:* Added in R01 (cross_city_move = true, support_requested = false), R15 (cross_city_move = true, support_requested = false).  
   - *Unresolved:* R04 (cross_city_move = false, but e is added).  

7. **Add section b (Onboarding contact)**  
   - *Applicability:* If `cross_city_move` is true.  
   - *Evidence:* Added in R02 (cross_city_move = true), R04 (cross_city_move = false, but added).  
   - *Unresolved:* Conflicting cases (e.g., R04 where `cross_city_move` is false but b is added).  

**Unresolved Alternatives:**  
- **Section f:** Conflicts arise when `normally_remote` is false but f is added (e.g., R05, R07).  
- **Section y:** R05 (support_requested = true, but y not added).  
- **Section x:** R04 (support_requested = false, but x added).  
- **Section d:** R06 (company_equipment = false, but d added).  
- **Section e:** R04 (cross_city_move = false, but e added).  
- **Section b:** R04 (cross_city_move = false, but b added).  

**Key Observations:**  
- **Section a** is universally required.  
- **Sections f, y, x, d, e, b** depend on specific facts but exhibit exceptions.  
- **Task success** often aligns with adding sections based on the above rules, but exceptions exist.  

**Recommendation:**  
Prioritize rules for sections a, f, y, x, and d based on clear patterns. For sections b and e, apply rules with caution, acknowledging potential exceptions. Further policy clarification is needed for unresolved cases.