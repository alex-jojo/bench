

**Skill: Onboarding Letter Section Inclusion Based on Flags**  
**Rules:**  
1. **Section a (Position & Start Date):** Always included.  
   - Required in all successful cases.  
2. **Section b (Contact Info):** Always included.  
   - Required in all successful cases.  
3. **Section c (Training):** Included if `cohort_training` is true.  
   - Confirmed in R01, R02, R05, R06, R18.  
4. **Section d (Handover):** Included if `handover_method` is specified (e.g., "desk pickup" or "courier delivery").  
   - Confirmed in R01, R02, R03, R04, R06, R07, R08, R09, R10, R12, R14, R18.  
   - **Unresolved:** R05 (handover_method present but d not included).  
5. **Section e (Relocation):** Included if `cross_city_move` is true or `support_requested` is true.  
   - Confirmed in R02, R03, R04, R05, R06, R07, R12, R14, R15, R18.  
   - **Unresolved:** R08 (cross_city_move true, support_requested false, e not included).  
6. **Section f (Access Slot):** Included if `normally_remote` is true.  
   - Confirmed in R01, R02, R05, R06, R08, R11, R12, R14, R15, R18.  
7. **Section x (Referral Code):** Included if `referral_code` is present in the reference.  
   - Confirmed in R06, R12, R18.  

**Unresolved Alternatives:**  
- **Section d:** Handover method presence does not guarantee inclusion (e.g., R05).  
- **Section e:** Cross-city move with no support request may or may not require relocation details (e.g., R08 vs. R09).  

**Policy Application:**  
- Always include sections a and b.  
- Include sections c, d, e, f, x based on flag values, but verify against reference data for consistency.  
- Resolve conflicts by prioritizing explicit flag-based rules (e.g., `cross_city_move` > `support_requested`).  

**Example:**  
For a work order with `cross_city_move: true` and `support_requested: false`, include **section e** if `relocation_contact` is present in the reference, but **section d** is always included if `handover_method` is specified.