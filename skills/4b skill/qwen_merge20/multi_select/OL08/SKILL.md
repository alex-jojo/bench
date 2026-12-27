

```markdown
# Onboarding Sections Based on Employee Attributes

## Application Procedure
1. **Add sections** based on the five facts provided in the work order.
2. **Check each catalog entry independently** against the facts and policy.
3. **Submit** when the draft contains each required section exactly once, in any order.

## Conditional Rules

### Required Sections
- **a (Appointment)**: Always required for onboarding, as the employee is new and needs a welcome process.
- **d (Equipment handover)**: Required when **company_equipment = true** (employee will receive equipment).
- **b (Onboarding contact)**: Implied by the need for a welcome letter, though not explicitly stated in the facts. Include if the policy allows it.

### Excluded Sections
- **e (Relocation support)**: Excluded because **support_requested = false**. The employee did not request relocation support.
- **f (Remote access)**: Excluded because **normally_remote = false**. The employee usually works on-site.
- **c (Training schedule)**: Excluded because **cohort_training = false**. The employee will not attend cohort training.
- **x (Referral award)**: Untested and not supported by the facts. No evidence links it to the employee’s status.
- **y (Anniversary benefit)**: Untested and not supported by the facts. No evidence links it to the employee’s status.

### Policy Ambiguities
- **d (Equipment handover)**: May apply even if **company_equipment = false**, but the policy explicitly states it depends on the fact. In this case, **company_equipment = true**, so it is required.
- **e (Relocation support)**: May apply if **support_requested = true**, but in this case, it is false, so it is excluded.
- **f (Remote access)**: May apply if **normally_remote = true**, but in this case, it is false, so it is excluded.

## Resolved Cases
- **a (Appointment)**: Required for onboarding, as the employee is new and needs a welcome process.
- **d (Equipment handover)**: Required because **company_equipment = true**.
- **b (Onboarding contact)**: Included if the policy allows it, though not explicitly required by the facts.

## Unresolved Cases
- **x (Referral award)** and **y (Anniversary benefit)**: Untested and not supported by the facts. Their inclusion depends on untested policy rules.
- **c (Training schedule)**: Excluded despite **cohort_training = false**, but the policy may allow it in some cases.

## Final Submission
Submit when the draft contains **a**, **d**, and **b** (if included). Do not include **e**, **f**, **c**, **x**, or **y** unless explicitly supported by the facts.
```