

```markdown
# Onboarding Section Selection Skill

## Application Procedure

1. **Always include** sections **a (Appointment)** and **b (Onboarding contact)** for all onboarding workflows.
2. **Check conditions** for other sections using the following rules:
   - **Relocation support (e)**: Required if `support_requested = true` **and** `cross_city_move = true`. Exclude if either fact is false.
   - **Training schedule (c)**: Required if `cohort_training = true`. Exclude if `cohort_training = false`.
   - **Equipment handover (d)**: Required if `company_equipment = true` **or** `normally_remote = true`. Exclude if both are false.
   - **Referral award (x)** and **Anniversary benefit (y)**: Include only if explicitly stated in the request or policy mandates them unconditionally (e.g., for all new hires). Exclude otherwise.
   - **Remote access (f)**: Required if `normally_remote = true`. Exclude if `normally_remote = false`.

## Conditional Rules

| Fact Condition | Section | Rule | Evidence |
|----------------|---------|------|----------|
| `cross_city_move = true` | a, d, y, x | Always include (R01, R14) | Observed in multiple trajectories |
| `support_requested = true` and `cross_city_move = true` | e | Required (R07, R19) | Exclusion in R02/R05 ruled out by `cross_city_move = false` |
| `cohort_training = true` | c | Required (R04, R19) | Omission in R08 untested; policy may vary |
| `company_equipment = true` or `normally_remote = true` | d | Required (R05, R06) | Conflicting evidence (R04) resolved by combining conditions |
| `normally_remote = true` | f | Required (R04) | Unconfirmed in R05; policy may vary |
| `support_requested = true` | e | Uncertain (R02, R07) | Requires `cross_city_move = true` for inclusion (R07) |
| `cohort_training = false` | c | Exclude (R19) | Policy does not require it for non-cohort training |
| `company_equipment = false` and `normally_remote = false` | d | Exclude (R04) | Policy may require d under other conditions |

## Unresolved Cases

- **Referral award (x)** and **Anniversary benefit (y)**: No direct policy linkage to facts (R01, R08). Include only if explicitly required by policy or request.
- **Remote access (f)**: Policy dependency on `normally_remote` is unclear (R05, R04). Exclude if `normally_remote = false` unless untested policy applies.
- **Training schedule (c)**: May be required for non-cohort training (R02) despite `cohort_training = false`. Further testing needed.

## Policy Notes

- Section names do not imply requirements (e.g., `e` ≠ `support_requested`).
- A single example cannot confirm universal rules (e.g., R08's inclusion of `y`).
- Exclude untested sections (`x`, `y`) unless explicitly mandated by policy or request.
```