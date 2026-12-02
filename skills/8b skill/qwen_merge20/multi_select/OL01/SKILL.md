

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Always include** sections "a" (Position & Start Date) and "b" (Contact Details).
2. **Evaluate flags**: Check `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
3. **Include conditional sections** based on flag values:
   - **Section "c" (Training Details)** if `cohort_training` is **true**.
   - **Section "d" (Handover Details)** if `cross_city_move` is **true** or `company_equipment` is **true**.
   - **Section "e" (Relocation Support)** if both `cross_city_move` and `support_requested` are **true**.
   - **Section "f" (Access Slot)** if `normally_remote` is **true**.
   - **Section "x" (Referral Code)** if `support_requested` is **true**.
4. **Verify field accuracy**: Ensure all fields in included sections match the reference data exactly.
5. **Avoid duplicates**: Do not include duplicate sections (e.g., "a" duplicated in R03).
6. **Submit** when all required sections are included with correct fields and no duplicates.

## Conditional Rules
- **Always required**:
  - Section "a" (Position & Start Date)
  - Section "b" (Contact Name & Email)

- **Conditional on flags**:
  - **Section "c"**: Required if `cohort_training` is **true**.
  - **Section "d"**: Required if `cross_city_move` is **true** or `company_equipment` is **true**.
  - **Section "e"**: Required if both `cross_city_move` and `support_requested` are **true**.
  - **Section "f"**: Required if `normally_remote` is **true**.
  - **Section "x"**: Required if `support_requested` is **true**.

- **Field accuracy**:
  - All fields in included sections must match the reference data exactly (e.g., R20's incorrect `access_slot` value caused task failure).

- **Duplicates**:
  - Duplicates (e.g., section "a" in R03) earn zero reward and invalidate the draft.

## Unresolved Cases
1. **Section "d" dependency**:
   - Conflicting evidence suggests `cross_city_move` or `company_equipment` may trigger section "d". Further testing is needed to resolve ambiguity.
2. **Section "e" conditions**:
   - R12 implies section "e" could require only one flag (`cross_city_move` or `support_requested`), but R07, R09, R10, R13, R18 confirm it requires **both** flags.
3. **Section "x" dependency**:
   - Section "x" is required if `support_requested` is **true**, but R02 shows it was incorrectly included when `support_requested` was **false** (reward 0).
4. **Field value errors**:
   - Incorrect field values (e.g., R20's `access_slot`) invalidate sections even if included.

## Notes
- **Policy constraints**: Sections depend on **at most two attributes** (e.g., `cross_city_move` and `support_requested` for section "e").
- **Untested combinations**: Rules for sections like "d" (e.g., `company_equipment` alone) or "e" (single flag) remain unconfirmed.
- **Generalization**: This skill applies to the observed instance (OL01). Additional testing is required for edge cases (e.g., `company_equipment` true without `cross_city_move`).
```