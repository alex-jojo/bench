

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure

1. **Determine Required Sections**: Evaluate each catalog section based on the employee's attributes and the fixed policy. Include sections that match the criteria defined in the policy.
2. **Check Field Accuracy**: Ensure all fields for included sections are correctly populated from the work order.
3. **Avoid Duplicates**: Include each required section exactly once. Duplicates or missing sections result in task failure.
4. **Submit**: Call `submit()` only when the draft contains all required sections with correct fields.

## Conditional Rules

### Required Sections Based on Attributes
- **Section a (Position/Start Date)**: Always required.
- **Section b (Contact Info)**: Always required.
- **Section c (Training)**: Required if `cohort_training: true`.
- **Section d (Handover)**: Required if `cross_city_move: true`.
- **Section e (Relocation)**: Required if `support_requested: true` **and** `cross_city_move: true`. If `cross_city_move: false` and `support_requested: true`, section e is **not required**.
- **Section f (Access Slot)**: Required if `normally_remote: true`.
- **Section g (Benefits)**: Required if `company_equipment: true`.

### Exclusions
- **Section e (Relocation)**: Excluded if `support_requested: false` or `cross_city_move: false`.
- **Section g (Benefits)**: Excluded if `company_equipment: false` or if the policy does not explicitly require it in this context.

## Unresolved Cases

1. **Relocation Section (e)**: 
   - **Conflict**: If `support_requested: true` and `cross_city_move: false`, the policy does not clarify whether section e is required. This remains unresolved.
   - **Evidence**: Some sources suggest section e is required when `support_requested: true`, but others indicate it depends on `cross_city_move`.

2. **Benefits Section (g)**:
   - **Conflict**: If `company_equipment: true`, is section g required? The policy does not explicitly define this, and the draft may omit it due to untested assumptions.
   - **Evidence**: The reference includes `benefit_name`, but the draft excludes it, leading to task failure in some cases.

3. **Access Slot Section (f)**:
   - **Conflict**: If `normally_remote: true`, is section f required? The policy mandates it, but the draft may include it with incorrect field values (e.g., wrong date).

## Policy Notes

- **Section Uniqueness**: Each required section must appear exactly once. Duplicates or missing sections invalidate the draft.
- **Field Accuracy**: Incorrect field values in included sections result in task failure, even if the section is present.
- **Policy Ambiguity**: The fixed policy does not explicitly define certain scenarios (e.g., `support_requested: true` with `cross_city_move: false` or `company_equipment: true` with `benefits`).

## Example Workflow

1. **Check Attributes**:
   - `cohort_training: true` → Include section c.
   - `cross_city_move: true` → Include section d.
   - `support_requested: true` → Include section e (if `cross_city_move: true`).
   - `normally_remote: true` → Include section f.
   - `company_equipment: true` → Include section g.

2. **Validate Fields**:
   - Ensure all fields in included sections match the reference data.

3. **Submit**:
   - Call `submit()` only when all required sections are included with correct fields.
```