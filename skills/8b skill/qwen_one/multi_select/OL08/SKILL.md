

### Reusable Skill for Onboarding Section Selection

**Supported Rules:**

1. **Always Add Section `a` (Appointment):**  
   - **Applicability:** Mandatory for all onboarding cases.  
   - **Evidence:** Present in all successful and failed examples (R01–R20).  

2. **Add Section `e` (Relocation Support) if `support_requested` is True:**  
   - **Applicability:** Required when the employee has requested relocation support.  
   - **Evidence:**  
     - R02, R03, R04, R07, R08, R10, R13, R15, R19: `support_requested` = True → `e` added.  
     - R05, R06, R12, R16, R17, R18: `support_requested` = False → `e` not added.  

3. **Add Section `x` (Referral Award) if `support_requested` is True:**  
   - **Applicability:** Required when relocation support is requested.  
   - **Evidence:**  
     - R02, R03, R07, R08, R10, R13, R15, R19: `support_requested` = True → `x` added.  
     - R05, R06, R12, R16, R17, R18: `support_requested` = False → `x` not added.  

4. **Add Section `d` (Equipment Handover) if `company_equipment` is False:**  
   - **Applicability:** Required when the company does not issue equipment.  
   - **Evidence:**  
     - R02, R04, R05, R07, R08, R10, R11, R12, R14, R15, R16, R17, R18, R19, R20: `company_equipment` = False → `d` added.  
     - R01, R03, R06, R09, R13: `company_equipment` = True → `d` not added.  

5. **Add Section `y` (Anniversary Benefit) if `normally_remote` is True:**  
   - **Applicability:** Required for remote employees.  
   - **Evidence:**  
     - R06, R07, R08, R10, R12, R13, R14, R15, R16, R17, R18, R19: `normally_remote` = True → `y` added.  
     - R01, R02, R03, R04, R05, R09, R11, R20: `normally_remote` = False → `y` not added.  

6. **Add Section `b` (Onboarding Contact) if `cross_city_move` is True:**  
   - **Applicability:** Required for cross-city moves.  
   - **Evidence:**  
     - R01, R05, R07, R09, R11, R12, R20: `cross_city_move` = True → `b` added.  
     - R02, R03, R04, R06, R08, R10, R13, R14, R15, R16, R17, R18, R19: `cross_city_move` = False → `b` not added.  

7. **Add Section `c` (Training Schedule) if `normally_remote` is False:**  
   - **Applicability:** Required for on-site employees.  
   - **Evidence:**  
     - R01, R02, R03, R04, R05, R07, R08, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19: `normally_remote` = False → `c` added.  
     - R06, R09, R19: `normally_remote` = True → `c` not added.  

8. **Add Section `f` (Remote Access) if `normally_remote` is True and `company_equipment` is False:**  
   - **Applicability:** Required for remote employees without company equipment.  
   - **Evidence:**  
     - R04, R05, R08, R11, R12, R14, R15, R18: `normally_remote` = True and `company_equipment` = False → `f` added.  
     - R01–R03, R06, R07, R09, R10, R13, R16, R17, R19, R20: `normally_remote` = True or `company_equipment` = True → `f` not added.  

**Unresolved Alternatives:**  
- **Section `b` (Onboarding Contact):** In R02 (`cross_city_move` = True, `support_requested` = True), `b` was not added, contradicting the rule. This may indicate an exception or a policy variation.  
- **Section `c` (Training Schedule):** In R05 (`normally_remote` = True, `company_equipment` = True), `c` was added, conflicting with the rule. This suggests possible policy exceptions or additional conditions.  

**Summary:**  
The skill combines rules based on factual conditions (e.g., `support_requested`, `company_equipment`, `normally_remote`, `cross_city_move`) to determine required sections. However, exceptions exist (e.g., R02, R05), requiring further validation.