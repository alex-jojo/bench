

# Onboarding Section Selection Skill

## Application Procedure

1. **Start with required sections:** Always add **a (Appointment)** as it is universally required for all onboarding tasks.
2. **Check conditional triggers:** Add sections based on the five factual attributes in the work order:
   - Add **e (Relocation support)** if `support_requested = true` (regardless of `cross_city_move`).
   - Add **d (Equipment handover)** if `company_equipment = true`.
   - Add **c (Training schedule)** if `cohort_training = true`.
   - Add **f (Remote access)** if `normally_remote = true`.
3. **Exclude unrelated sections:** Never add **x (Referral award)** or **y (Anniversary benefit)** unless explicitly tied to the request (not observed in this instance).
4. **Handle unresolved cases:**
   - **b (Onboarding contact):** Not required by policy, but may be context-dependent. Do not add unless explicitly mandated by additional evidence.
   - **f (Remote access):** If `normally_remote = false` but `f` was added in the trajectory, this may indicate an exception or misalignment. Follow policy unless evidence confirms an override.
   - **d (Equipment handover):** If `company_equipment = true` but `d` was not added, verify if policy allows substitution with another section (e.g., `f`) or if it was an error.

5. **Submit only when all required sections are included exactly once.**

---

## Conditional Rules

| Section | Condition | Policy Dependency |
|--------|-----------|-------------------|
| **a** | Always | Universal requirement for onboarding |
| **b** | Unresolved | Not required by policy; test in future cases |
| **c** | `cohort_training = true` | Required when employee attends cohort training |
| **d** | `company_equipment = true` | Required when equipment is issued |
| **e** | `support_requested = true` | Required regardless of `cross_city_move` |
| **f** | `normally_remote = true` | Required for remote employees (conflicting evidence exists for `normally_remote = false`) |
| **x** | Never | Not required unless explicitly tied to referral policy |
| **y** | Never | Not required unless explicitly tied to anniversary policy |

---

## Unresolved Cases

1. **Section `b` (Onboarding contact):** No explicit policy rule confirms its necessity. Some trajectories include it, but it is not rewarded in all cases. Further testing is needed to determine if it is universally required or context-dependent.
2. **Section `f` (Remote access):** Evidence is split between requiring it only when `normally_remote = true` (R06, R17) and including it regardless (R07, R13). Policy may allow exceptions, but this remains unconfirmed.
3. **Section `d` (Equipment handover):** Some trajectories include it when `company_equipment = true` (R05, R06), while others omit it (R07, R13). Policy may require it, but this is not definitively resolved.

---

## Example Workflow

- **Input facts:** `support_requested = true`, `company_equipment = true`, `normally_remote = true`, `cross_city_move = true`, `cohort_training = false`.
- **Steps:**
  1. Add `a` (Appointment) → rewarded.
  2. Add `e` (Relocation support) → required due to `support_requested = true`.
  3. Add `d` (Equipment handover) → required due to `company_equipment = true`.
  4. Add `f` (Remote access) → required due to `normally_remote = true`.
  5. Exclude `c`, `b`, `x`, `y` (no policy triggers).
  6. Submit → task success if all required sections are included.

---

## Notes

- **Task failure** may occur if sections are added in the wrong order, duplicated, or excluded when required.
- **Unrewarded sections** (e.g., `x`, `y`) indicate they are not policy-compliant.
- **Conflicting evidence** (e.g., `f` when `normally_remote = false`) must be resolved through further testing or policy clarification.