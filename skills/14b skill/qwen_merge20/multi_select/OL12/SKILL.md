

```markdown
# Onboarding Section Selection Skill

## Application Procedure

1. **Initialize** an empty draft array.
2. **Add sections** one at a time using `add_section(section)` based on the five facts in the work order.
3. **Submit** the draft when all required sections are added exactly once, in any order.
4. **Avoid duplicates**, unneeded sections, or sections not supported by the facts.

---

## Conditional Rules

### Always Required
- **a (Appointment)**: Always required for new hires.
- **b (Onboarding contact)**: Always required to assign a point of contact.

### Conditionally Required
- **d (Equipment handover)**: Required if `company_equipment = true`.
- **f (Remote access)**: Required if `normally_remote = true`.
- **e (Relocation support)**: Required if `cross_city_move = true` (regardless of `support_requested`).  
  - *Note*: `support_requested = true` may also trigger `e`, but this is untested and conflicts with some trajectories.
- **c (Training schedule)**: Required if `cohort_training = true`.  
  - *Unresolved*: Trajectory R13 added `c` when `cohort_training = false`, suggesting a potential policy exception.

---

## Excluded Sections

- **x (Referral award)** and **y (Anniversary benefit)**:  
  - *Not required* unless explicitly tied to unobserved conditions (e.g., referrals, anniversaries).  
  - *Note*: Some trajectories (e.g., R08, R13) included `x` and `y` without factual justification, but this may reflect policy anomalies or untested dependencies.

---

## Unresolved Cases

1. **Relocation support (e)**:  
   - Conflicting evidence: Some trajectories require `e` when `support_requested = true` (R02, R07), while others require it only when `cross_city_move = true` (R18, R20).  
   - *Resolution needed*: Determine if `e` is required for `support_requested = true` or only when `cross_city_move = true`.

2. **Training schedule (c)**:  
   - Trajectory R13 added `c` when `cohort_training = false`, contradicting the rule that `c` is required only when `cohort_training = true`.  
   - *Resolution needed*: Clarify if `c` is required for all onboarding workflows or only when `cohort_training = true`.

3. **Referral award (x) and Anniversary benefit (y)**:  
   - No clear factual link to their inclusion. Some trajectories (R08, R13) rewarded them despite no evidence of referrals or anniversaries.  
   - *Resolution needed*: Confirm if `x` and `y` are universally required or tied to unobserved conditions.

---

## Example Workflow

Given:  
- `cross_city_move = true`  
- `company_equipment = true`  
- `normally_remote = false`  
- `cohort_training = true`  
- `support_requested = false`

**Steps**:  
1. Add `a` (Appointment) ✅  
2. Add `b` (Onboarding contact) ✅  
3. Add `d` (Equipment handover) ✅ (`company_equipment = true`)  
4. Add `e` (Relocation support) ✅ (`cross_city_move = true`)  
5. Add `c` (Training schedule) ✅ (`cohort_training = true`)  
6. Submit ✅  

**Result**: Task success with sections `[a, b, d, e, c]`.
```