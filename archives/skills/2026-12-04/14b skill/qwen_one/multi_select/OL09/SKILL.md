

### Reusable Skill for Onboarding Letter Section Inclusion

**Rules for Section Inclusion:**

1. **Always Required:**
   - **Section a**: Contains position and start date. *Always required* for every employee.
   - **Section b**: Contains contact name and email. *Always required* for every employee.

2. **Conditionally Required:**
   - **Section c** (Training session and date): Included **only if** `cohort_training` is **true**.
   - **Section d** (Handover method and date): Included **only if** `company_equipment` is **true**.
   - **Section e** (Relocation contact and deadline): Included **only if** `cross_city_move` is **true**.
   - **Section f** (Access slot): Included **only if** `normally_remote` is **true**.

3. **Excluded Sections:**
   - **Section x** (Referral code): *Never required* in any case. Its inclusion in some failed attempts (e.g., R02, R06, R18) caused errors, indicating it is not part of the fixed policy.

---

### Evidence and Validation:

- **R01, R04, R07, R12, R15**: All successful cases align with the rules. For example, R01 included sections `a, b, e, f` due to `cross_city_move: true` and `normally_remote: true`.
- **R05**: Failed due to missing section `f` (though `normally_remote: true`), highlighting the necessity of `f` when `normally_remote` is true.
- **R02**: Included unnecessary section `x` (referral code), which is not required, leading to task failure despite correct inclusion of other sections.
- **R16**: Task failed due to an incorrect field value in section `f`, not its inclusion, confirming that `f` is correctly required when `normally_remote: true`.

---

### Unresolved Cases:
- No evidence suggests that `support_requested` affects section inclusion. It appears irrelevant to the policy.
- No counterexamples contradict the rules derived. All observed failures stem from missing required sections, incorrect field values, or including irrelevant sections (e.g., `x`).