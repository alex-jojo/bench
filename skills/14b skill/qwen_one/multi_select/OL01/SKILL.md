

### Reusable Skill for Section Selection

**Key Rules:**
1. **Always add "a" (Appointment)** as it is required in every successful case.
2. **Add "x" (Referral award) and "y" (Anniversary benefit)** if **support_requested** is true (evident in R03, R04, R07, R14, R20).
3. **Add "f" (Remote access)** if **normally_remote** is true (R01, R02, R03, R07, R17).
4. **Add "b" (Onboarding contact)** if **cross_city_move** is true (R03, R04, R14).
5. **Add "c" (Training schedule)** if **cohort_training** is true (R03, R04, R14, R20).
6. **Add "d" (Equipment handover)** if **company_equipment** is true (R04, R14, R20), though exceptions exist (e.g., R01, R02, R05).

**Unresolved Cases:**
- **"d" (Equipment handover)** is inconsistently applied when **company_equipment** is true (e.g., R01: company_equipment = true but d not added; R04: company_equipment = false but d added). This suggests **d** may depend on additional factors not captured in the facts.
- **"e" (Relocation support)** appears in R01 (support_requested = false) and R03 (support_requested = true), but its inclusion lacks a clear rule. It may be deprecated or context-dependent.

**Validation:**
- Successful cases (e.g., R01, R02, R03) align with the above rules, except for exceptions noted.
- Failed cases (e.g., R05, R09, R10) often include **d** when **company_equipment** is false or omit **x/y** when **support_requested** is true, violating the rules.