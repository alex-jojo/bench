

```markdown
# Onboarding Section Selection Skill

## Application Procedure
1. **Check `cohort_training`**:
   - If `true`, add **`c` (Training schedule)`**.
   - If `false`, do not add `c`.

2. **Check `company_equipment`**:
   - If `true`, add **`d` (Equipment handover)`**.
   - If `false`, do not add `d`.

3. **Check `cross_city_move` and `support_requested`**:
   - If `cross_city_move` is `true` and `support_requested` is `true`, add **`e` (Relocation support)`**.
   - If `cross_city_move` is `true` and `support_requested` is `false`, do not add `e`.
   - If `cross_city_move` is `false`, do not add `e`.

4. **Check `normally_remote`**:
   - If `true`, add **`f` (Remote access)`**.
   - If `false`, do not add `f`.

5. **Always add `a` (Appointment)`**:
   - Required for onboarding coordination, regardless of other factors.

6. **Check `support_requested` and `cross_city_move`**:
   - If `support_requested` is `true` and `cross_city_move` is `true`, add **`e` (Relocation support)`**.
   - If `support_requested` is `true` but `cross_city_move` is `false`, do not add `e`.

7. **Check `normally_remote` and `cross_city_move`**:
   - If `normally_remote` is `true` and `cross_city_move` is `true`, add **`f` (Remote access)`**.
   - If `normally_remote` is `true` but `cross_city_move` is `false`, do not add `f`.

## Conditional Rules
- **`a` (Appointment)`**: Always required for onboarding.
- **`c` (Training schedule)`**: Required only if `cohort_training` is `true`.
- **`d` (Equipment handover)`**: Required only if `company_equipment` is `true`.
- **`e` (Relocation support)`**: Required if `support_requested` is `true` and `cross_city_move` is `true`. Not required if `support_requested` is `false` or `cross_city_move` is `false`.
- **`f` (Remote access)`**: Required only if `normally_remote` is `true`.

## Unresolved Cases
- **`x` (Referral award)`**: No direct fact links to the request. Policy may require it under unspecified conditions, but no clear rule exists.
- **`y` (Anniversary benefit)`**: Not applicable for new hires starting in 2027. Policy does not explicitly link it to the facts.
- **`b` (Onboarding contact)`**: Required in some cases (e.g., when `cross_city_move` is `true`), but no universal rule exists. Policy may vary.

## Policy Notes
- **`e` (Relocation support)`**: May be required regardless of `support_requested` if `cross_city_move` is `true`, but this is unconfirmed.
- **`d` (Equipment handover)`**: May be required even if `company_equipment` is `false`, but this is untested.
- **`x` and `y`**: Unverified policy-driven additions not tied to the facts.

## Submission Guidelines
- Submit only the sections identified by the rules above.
- Do not include untested or unrelated sections (e.g., `x`, `y`).
- Ensure each required section is added exactly once.
```