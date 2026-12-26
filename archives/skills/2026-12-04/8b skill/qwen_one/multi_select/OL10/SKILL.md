

### Reusable Skill for Onboarding Letter Preparation

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required.
2. **Section 'b' (Contact Name & Email):** Always required.
3. **Section 'c' (Training Session & Date):** Required if `cohort_training` is true.
4. **Section 'd' (Handover Method & Date):** Required if `cross_city_move` is true **or** `company_equipment` is true.
5. **Section 'e' (Relocation Contact & Deadline):** Required if `cross_city_move` is true.
6. **Section 'f' (Access Slot):** Required if `normally_remote` is true.

**Unresolved Alternatives:**
- **Section 'x' (Referral Code):** Not consistently required. Its inclusion appears to be optional or based on unverified criteria (e.g., `support_requested`). Avoid including it unless explicitly validated by the policy.

**Evidence:**
- **Sections 'a' and 'b'** are present in all successful drafts (R03, R04, R05, R06, R08, R10, R12, R13, R16, R17, R20).
- **Section 'c'** is included only when `cohort_training` is true (R04, R08, R10, R12, R15, R18, R20).
- **Section 'd'** is included when `cross_city_move` or `company_equipment` is true (R02, R04, R06, R08, R10, R12, R13, R14, R16, R17, R18, R19).
- **Section 'e'** is included when `cross_city_move` is true (R01, R04, R07, R08, R10, R13, R14, R17, R18, R19).
- **Section 'f'** is included when `normally_remote` is true (R04, R05, R06, R08, R10, R12, R13, R16, R17, R18).

**Counterexamples:**
- **R03** (cross_city_move false, company_equipment true): Section 'd' is included, aligning with the rule.
- **R07** (cross_city_move true): Section 'd' is missing due to a duplicate section 'a' error, not a rule violation.
- **R05** (support_requested true): Section 'x' is not included, indicating it is not required.

**Conclusion:**
Follow the rules above to ensure all required sections are included with correct fields. Avoid including section 'x' unless explicitly mandated by additional policy.