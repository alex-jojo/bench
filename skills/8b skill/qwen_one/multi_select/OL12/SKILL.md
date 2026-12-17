

### Skill: Onboarding Section Selection Rule

**Supported Rules:**
1. **Always add section `a` (Appointment)**  
   - *Reason:* All successful outcomes include `a`, indicating it is universally required.

2. **Add `b` (Onboarding contact) if `cross_city_move` is true**  
   - *Evidence:* R02, R04, R05, R13, R16, R19, R20 (successful cases where `cross_city_move` is true include `b`).  
   - *Counterexample:* R06 (cross_city_move false, but `b` was added). However, R06's outcome was unsuccessful, suggesting this rule may have exceptions.

3. **Add `e` (Relocation support) if `cross_city_move` is true**  
   - *Evidence:* R02, R04, R05, R13, R16, R19, R20 (successful cases with `cross_city_move` true include `e`).  
   - *Counterexample:* R02 (support_requested true, but `e` was not added). This may indicate a conflict between `cross_city_move` and `support_requested` rules.

4. **Add `x` (Referral award) if `support_requested` is true**  
   - *Evidence:* R01, R02, R03, R06, R08, R09, R10, R11, R12, R13, R17, R19 (successful cases with `support_requested` true include `x`).  
   - *Counterexample:* R04 (support_requested false, but `x` was not added; outcome was successful, suggesting `x` may be optional).

5. **Add `y` (Anniversary benefit) if `normally_remote` is true**  
   - *Evidence:* R01, R03, R04, R08, R09, R10, R11, R13, R14, R17, R19, R20 (successful cases with `normally_remote` true include `y`).  
   - *Counterexample:* R11 (normally_remote false, but `y` was added). This suggests `y` may be required in other contexts, such as when `support_requested` is true.

6. **Add `c` (Training schedule) if `cohort_training` is true**  
   - *Evidence:* R04, R13, R14, R17, R19 (successful cases with `cohort_training` true include `c`).  
   - *Counterexample:* R04 (cohort_training true, but `c` was not added; outcome was successful, indicating possible exceptions).

7. **Add `d` (Equipment handover) if `company_equipment` is true**  
   - *Evidence:* R06, R15, R18 (successful cases with `company_equipment` true include `d`).  
   - *Counterexample:* R01 (company_equipment true, but `d` was not added; outcome was successful, suggesting exceptions).

**Unresolved Alternatives:**  
- **Conflict between `cross_city_move` and `support_requested`:** R02 and R04 show conflicting rules for `e` and `x`.  
- **Ambiguity in `y` requirement:** `y` is added in cases where `normally_remote` is false (e.g., R11), suggesting additional conditions.  
- **Exceptions for `c` and `d`:** Successful outcomes sometimes omit `c` or `d` despite their conditions being true, indicating potential rule overrides or context-dependent requirements.

**Citations:**  
- R01: `a`, `x`, `y` added; `support_requested` true, `normally_remote` true.  
- R04: `b`, `e`, `y` added; `cross_city_move` true, `support_requested` false.  
- R11: `y` added despite `normally_remote` false.  
- R06: `b` added despite `cross_city_move` false.  

This skill provides a framework for selecting sections based on the given facts, but unresolved cases require further analysis.