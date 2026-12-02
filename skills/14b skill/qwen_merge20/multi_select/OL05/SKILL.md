

# Onboarding Letter Section Inclusion Skill

## Application Procedure

1. **Start with always-required sections**:
   - Always include **section 'a'** (position, start_date) and **section 'b'** (contact_name, contact_email) unconditionally, as they are foundational to onboarding.

2. **Evaluate conditional sections**:
   - **Section 'd'** (handover_method, handover_date): Include if `company_equipment` is **true**.
   - **Section 'e'** (relocation_contact, relocation_deadline): Include if **both** `cross_city_move` and `support_requested` are **true**.
   - **Section 'f'** (access_slot): Include if `normally_remote` is **true** **or** the `access_slot` field exists in the reference data (e.g., "2027-12-13 14:00 UTC").
   - **Section 'c'** (training_session, training_date): Include if `cohort_training` is **true**.

3. **Field accuracy**:
   - Copy all field values **verbatim** from the work order's reference data. Any deviation (e.g., altering "courier delivery" to "Unassigned") invalidates the section, even if it is included.

4. **Avoid duplicates**:
   - Do not include duplicate sections (e.g., writing section 'a' twice). Duplicates earn zero credit even if fields are correct.

5. **Submit**:
   - Call `submit()` only when the draft contains **exactly one copy** of every required section, with **all fields correct**.

---

## Conditional Rules

| Section | Condition | Notes |
|--------|-----------|-------|
| **a** | Always required | No exceptions. |
| **b** | Always required | No exceptions. |
| **c** | `cohort_training = true` | Not tested in all cases. |
| **d** | `company_equipment = true` | Confirmed in R04, R07, R11. |
| **e** | `cross_city_move = true` **and** `support_requested = true` | Confirmed in R07, R15. |
| **f** | `normally_remote = true` **or** `access_slot` exists in reference | Conflicting evidence: R04/R07 (true) vs. R05 (true → section e required). Unclear if `normally_remote` triggers both e and f. |

---

## Unresolved Cases

- **Section 'e' (relocation)**: Whether `support_requested = true` alone (without `cross_city_move`) triggers inclusion is **untested**.
- **Section 'f' (access slot)**: Whether `normally_remote = false` but `access_slot` exists in the reference still requires section f is **unclear**.
- **Section 'c' (training)**: Whether `cohort_training = true` is the only condition for inclusion (no evidence of other triggers).
- **Section 'x' (referral code)**: Whether `normally_remote = true` excludes it (R18) vs. whether it is required under other conditions (e.g., `support_requested = true`) remains **uncertain**.

---

## Policy Constraints

- **No section can depend on more than two attributes** (per policy). Rules must align with this.
- **Failed submissions** (e.g., R20) are due to **incorrect field values**, not missing sections. Always validate field values against the reference data.
- **Duplicate sections** (e.g., R15) invalidate the letter, even if fields are correct. Ensure each section is written **once**.

---

## Example Workflow

1. **Check reference data** for `position`, `start_date`, `contact_name`, and `contact_email` → include **a** and **b**.
2. If `company_equipment = true`, include **d** with exact `handover_method` and `handover_date` from the reference.
3. If `cross_city_move = true` and `support_requested = true`, include **e** with exact `relocation_contact` and `relocation_deadline`.
4. If `normally_remote = true` or `access_slot` is present, include **f** with exact `access_slot` value.
5. Validate all fields against the reference. If any field is incorrect (e.g., `access_slot` date mismatch), the task fails.
6. Submit when all required sections are included **once** with **correct fields**.