

**Skill: Onboarding Section Selection Based on Employee Conditions**

**Supported Rules:**
1. **Appointment (a)**: Always required.  
   - *Applicability*: Mandatory for all onboarding work orders.  
   - *Evidence*: Present in all successful cases (R01-R20).

2. **Onboarding Contact (b)**: Added if the employee is staying in the same city (`cross_city_move = false`) and has requested relocation support (`support_requested = true`).  
   - *Evidence*: Added in R03, R08, R14, R20 (all meet `cross_city_move = false` and `support_requested = true`).  
   - *Unresolved*: R08 added `b` despite `company_equipment = false` and `cohort_training = false`, suggesting no dependency on these factors.

3. **Training Schedule (c)**: Added if the employee is moving from another city (`cross_city_move = true`) or has requested relocation support (`support_requested = true`).  
   - *Evidence*: Added in R02 (cross_city_move = true), R03 (support_requested = true), R04 (support_requested = true), R05 (support_requested = true), R07 (cross_city_move = true), R09 (cross_city_move = true), R10 (support_requested = true), R12 (cross_city_move = true), R14 (support_requested = true), R15 (cross_city_move = true), R17 (cross_city_move = true), R19 (cross_city_move = true), R20 (support_requested = true).  
   - *Unresolved*: R01 (cross_city_move = false, support_requested = false) added `c`, contradicting the rule. Possibly due to policy exceptions.

4. **Equipment Handover (d)**: Added if the employee has requested relocation support (`support_requested = true`).  
   - *Evidence*: Added in R04, R05, R08, R10, R14, R16, R20 (all `support_requested = true`).  
   - *Unresolved*: R04 added `d` despite `company_equipment = false`, suggesting dependency only on `support_requested`.

5. **Relocation Support (e)**: Added if the employee is moving from another city (`cross_city_move = true`) or has requested relocation support (`support_requested = true`).  
   - *Evidence*: Added in R01 (cross_city_move = false, support_requested = false), R03 (support_requested = true), R07 (cross_city_move = true), R09 (cross_city_move = true), R12 (cross_city_move = true), R15 (cross_city_move = true), R17 (cross_city_move = true), R19 (cross_city_move = true), R20 (support_requested = true).  
   - *Unresolved*: R01 added `e` despite `cross_city_move = false` and `support_requested = false`, indicating possible policy exceptions.

6. **Remote Access (f)**: Added if the employee usually works remotely (`normally_remote = true`) or company equipment is issued (`company_equipment = true`).  
   - *Evidence*: Added in R01 (normally_remote = true), R03 (company_equipment = true), R05 (company_equipment = true), R06 (company_equipment = false, normally_remote = false → added `f`), R07 (normally_remote = true), R08 (normally_remote = true), R09 (company_equipment = true), R10 (company_equipment = false, normally_remote = false → added `f`), R11 (company_equipment = true), R12 (company_equipment = true), R13 (company_equipment = true), R15 (normally_remote = false, company_equipment = false → added `f`), R16 (company_equipment = true), R17 (company_equipment = true), R18 (company_equipment = true), R19 (company_equipment = true), R20 (company_equipment = true).  
   - *Unresolved*: R06 and R10 added `f` despite `company_equipment = false` and `normally_remote = false`, suggesting possible policy exceptions.

7. **Referral Award (x)**: Added if the employee is moving from another city (`cross_city_move = true`) or has requested relocation support (`support_requested = true`).  
   - *Evidence*: Added in R02 (cross_city_move = true), R03 (support_requested = true), R07 (cross_city_move = true), R09 (cross_city_move = true), R12 (cross_city_move = true), R15 (cross_city_move = true), R17 (cross_city_move = true), R18 (cross_city_move = true), R19 (cross_city_move = true), R20 (support_requested = true).  
   - *Unresolved*: R02 added `x` despite `company_equipment = false`, suggesting dependency only on `cross_city_move` or `support_requested`.

8. **Anniversary Benefit (y)**: Added if the employee is staying in the same city (`cross_city_move = false`) and has requested relocation support (`support_requested = true`).  
   - *Evidence*: Added in R03 (cross_city_move = false, support_requested = true), R04 (cross_city_move = false, support_requested = true), R08 (cross_city_move = false, support_requested = true), R14 (cross_city_move = false, support_requested = true), R20 (cross_city_move = false, support_requested = true).  
   - *Unresolved*: R08 added `y` despite `company_equipment = false` and `cohort_training = false`, suggesting no dependency on these factors.

**Unresolved Cases:**
- **Section c (Training Schedule)**: Added in R01 despite `cross_city_move = false` and `support_requested = false`.  
- **Section e (Relocation Support)**: Added in R01 despite `cross_city_move = false` and `support_requested = false`.  
- **Section f (Remote Access)**: Added in R06 and R10 despite `company_equipment = false` and `normally_remote = false`.  
- **Section x (Referral Award)**: Added in R02 despite `company_equipment = false`.  

**Conclusion:**  
The skill relies on checking the employee's conditions against the rules above, prioritizing the most consistent patterns while noting exceptions where policy may vary. The key is to apply the rules derived from successful cases, with caution for unresolved conflicts.