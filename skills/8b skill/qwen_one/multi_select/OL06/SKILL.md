

### Reusable Skill: Onboarding Section Selection Rule Set

#### **Supported Rules**  
1. **Always Required**  
   - **Section `a` (Appointment)** is **always** added.  
     *Evidence*: All 20 examples include `a` in the draft.  

2. **Cohort Training Dependency**  
   - **Section `c` (Training schedule)** is required **if** `cohort_training` is true.  
     *Evidence*: R01, R02, R05, R07, R15, R17 all add `c` when `cohort_training` is true.  
     *Counterexample*: R03 adds `c` despite `cohort_training` being true, but this may reflect an error or unobserved policy.  

3. **Cross-City Move Dependency**  
   - **Section `d` (Equipment handover)** is required **if** `cross_city_move` is true.  
     *Evidence*: R01, R02, R05, R07, R15, R17 add `d` when `cross_city_move` is true.  
     *Unresolved*: R03 adds `d` despite `cross_city_move` being false (possibly due to `company_equipment` being true).  

4. **Relocation Support Dependency**  
   - **Section `e` (Relocation support)** is required **if** `cross_city_move` is true.  
     *Evidence*: R01, R02, R05, R07, R15, R17 add `e` when `cross_city_move` is true.  
     *Counterexample*: R02 adds `e` even when `support_requested` is false, suggesting policy overrides.  

5. **Remote Access Dependency**  
   - **Section `f` (Remote access)** is required **if** `normally_remote` is true.  
     *Evidence*: R03, R04, R09, R10, R11, R12, R15, R19 add `f` when `normally_remote` is true.  
     *Unresolved*: R01 adds `f` despite `normally_remote` being false (possibly due to `company_equipment` being true).  

6. **Relocation Support Request Dependency**  
   - **Section `x` (Referral award)** is required **if** `support_requested` is true.  
     *Evidence*: R01, R03, R05, R09, R15, R19 add `x` when `support_requested` is true.  
     *Counterexample*: R02 adds `x` despite `support_requested` being false, suggesting policy overrides.  

7. **Anniversary Benefit Dependency**  
   - **Section `y` (Anniversary benefit)** is required **if** `normally_remote` is false (works on-site).  
     *Evidence*: R01, R03, R07, R10, R12, R17, R19 add `y` when `normally_remote` is false.  
     *Unresolved*: R05 adds `y` despite `normally_remote` being true (possibly due to `support_requested` being true).  

#### **Unresolved Alternatives**  
- **Section `d`** may depend on `company_equipment` (e.g., R03 adds `d` when `company_equipment` is true, even with `cross_city_move` false).  
- **Section `f`** may depend on `company_equipment` (e.g., R01 adds `f` despite `company_equipment` being true).  
- **Section `x`** may depend on `support_requested` or `cross_city_move` (e.g., R02 adds `x` despite `support_requested` being false).  

#### **Policy Ambiguities**  
- Some sections (e.g., `e`, `x`, `y`) are added even when their direct conditions are not met, suggesting policy overrides or unobserved dependencies.  
- **Section `b` (Onboarding contact)** is inconsistently added (e.g., R05 adds `b` when `support_requested` is false).  

#### **Final Skill**  
Use the rules above to select sections based on the facts, but prioritize `a` as always required. For other sections, apply the rules strictly, but account for unresolved dependencies (e.g., `d`, `f`, `x`, `y`) by checking additional factors like `company_equipment` or `support_requested` when direct conditions are ambiguous.