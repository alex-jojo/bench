

### Reusable Skill: Onboarding Section Selection Rules

**Supported Rules:**
1. **Always Add:**  
   - `a` (Appointment) and `b` (Onboarding contact) are always required, regardless of other facts.

2. **Conditional Additions:**  
   - **`c` (Training schedule):** Required if `cohort_training` is true.  
   - **`d` (Equipment handover):** Required if `company_equipment` is true.  
   - **`e` (Relocation support):** Required if `support_requested` is true.  
   - **`f` (Remote access):** Required if `normally_remote` is true.  
   - **`x` (Referral award):** Required if `cross_city_move` is true.  
   - **`y` (Anniversary benefit):** Required if `cross_city_move` is true **and** `support_requested` is true.  

**Unresolved Alternatives:**  
- **`e` (Relocation support):** In some cases (e.g., R01), `e` was not added despite `support_requested` being true. This may indicate a dependency on `cross_city_move` (e.g., `e` is only required if relocation support is requested **and** the employee is moving).  
- **`y` (Anniversary benefit):** In R01, `y` was not added despite both `cross_city_move` and `support_requested` being true. This could imply an exception for specific roles or additional criteria.  

**Citations:**  
- **`a` and `b`:** Added in all episodes (R01–R20).  
- **`c`:** Added in R01, R03, R09, R17, R19 (when `cohort_training` is true).  
- **`d`:** Added in R02, R05, R16 (when `company_equipment` is true).  
- **`e`:** Added in R03, R06, R07, R08, R11, R12, R15, R18, R20 (when `support_requested` is true).  
- **`f`:** Added in R05, R08, R11, R12, R15, R18, R20 (when `normally_remote` is true).  
- **`x`:** Added in R01, R03, R04, R08, R13, R17, R19, R20 (when `cross_city_move` is true).  
- **`y`:** Added in R05, R07, R08, R11, R12, R15, R18, R20 (when `cross_city_move` and `support_requested` are both true).  

**Note:** Some cases (e.g., R01, R05) show discrepancies, suggesting unresolved dependencies or exceptions. Further analysis of role-specific policies may clarify these rules.