

**Reusable Skill: Onboarding Section Selection Rules**

**Supported Rules:**
1. **Appointment (a):** Always required.  
   - *Evidence:* All successful cases (R01, R04, R07, R10, R13, R15, R19) include "a" in their drafts.  
   - *Unresolved:* No counterexamples found; this rule is consistently applied.

2. **Training Schedule (c):** Required if `cohort_training` is true.  
   - *Evidence:* Cases with `cohort_training` true (R01, R02, R07, R08, R13, R15) include "c".  
   - *Counterexample:* R08 had `cohort_training` false but added "c" (rewarded). However, this may reflect a policy exception or tool behavior, not a rule.  

3. **Equipment Handover (d):** Required if `company_equipment` is true.  
   - *Evidence:* Cases with `company_equipment` true (R02, R03, R07, R10, R13, R19) include "d".  
   - *Counterexample:* R01 had `company_equipment` false but added "d" (rewarded). This may indicate a policy inconsistency or tool error.

4. **Relocation Support (e):** Required if `support_requested` is true.  
   - *Evidence:* All cases with `support_requested` true (R01, R02, R03, R04, R05, R07, R08, R10, R11, R13, R15, R19) include "e".  
   - *Unresolved:* R02 had `support_requested` true but failed (task_success false), possibly due to other unmet rules.

5. **Onboarding Contact (b):** Required if `cross_city_move` is true.  
   - *Evidence:* Cases with `cross_city_move` true (R03, R06, R07, R10, R15, R17, R19) include "b".  
   - *Counterexample:* R03 had `cross_city_move` true but failed (task_success false), suggesting possible dependency on other factors.

6. **Remote Access (f):** Required if `normally_remote` is true.  
   - *Evidence:* Cases with `normally_remote` true (R04, R05, R08, R10, R11, R15) include "f".  
   - *Counterexample:* R01 had `normally_remote` false but added "f" (rewarded), indicating potential policy ambiguity.

**Unresolved Alternatives:**
- **Referral Award (x) & Anniversary Benefit (y):** Added in some cases (e.g., R01, R04, R05, R07, R10, R13, R15, R19) but not others.  
  - *Possible Rule:* May depend on `support_requested` or `cross_city_move`, but no clear pattern.  
  - *Unresolved:* No consistent rule identified; inclusion appears arbitrary or based on additional factors.  

**Key Takeaways:**  
- Prioritize sections based on explicit facts (`cohort_training`, `company_equipment`, etc.).  
- Address unresolved cases (e.g., x/y) cautiously, as their inclusion may depend on unobserved policies.  
- Validate against counterexamples (e.g., R02, R03) to refine rules iteratively.  

**Example Application:**  
For an employee with `cross_city_move` true, `support_requested` true, and `company_equipment` true, required sections are: **a, b, d, e**. Add **x/y** if policy permits.