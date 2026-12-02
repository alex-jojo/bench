

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure

1. **Always Include** sections `a` (position/start date) and `b` (contact info), as they are required regardless of flags (confirmed in all episodes).
2. **Conditionally Include** sections based on flag combinations:
   - **Section `c` (training details)**: Include if `cohort_training` is **true**.
   - **Section `e` (relocation details)**: Include if **either** `cross_city_move` or `support_requested` is **true** (e.g., R03, R07, R15). However, some episodes (R02, R12) suggest both flags may be required; this remains **uncertain**.
   - **Section `f` (access slot)**: Include if `normally_remote` is **true** (R07, R12) **or** `handover_method` is "desk pickup" (R20). Field accuracy is critical (R04).
   - **Section `d` (equipment)**: Include if `company_equipment` is **true** (R05, R17), but this is **unconfirmed** due to conflicting evidence (R12, R13).
3. **Exclude** sections not required by the above rules (e.g., `x` for referral code if `company_equipment` is **false** (R14), or if `support_requested` is **false** (R02)).
4. **Avoid Duplicates**: Writing the same section more than once results in task failure (R15).

## Conditional Rules

| Section | Condition | Evidence |
|--------|-----------|----------|
| `a` | Always required | All episodes (R01–R20) |
| `b` | Always required | All episodes (R01–R20) |
| `c` | `cohort_training: true` | R04, R05, R11, R12, R17, R19 |
| `d` | `company_equipment: true` | R05, R17 (but R12, R13 contradict) |
| `e` | `cross_city_move: true` **or** `support_requested: true` | R03, R07, R15 (conflict with R02, R12) |
| `f` | `normally_remote: true` **or** `handover_method: "desk pickup"` | R07, R12, R20 (R04 shows field accuracy is critical) |
| `x` | Exclude if `company_equipment: false` | R14 (untested if required when `company_equipment: true`) |

## Unresolved Cases

- **Section `d` (equipment)**: Whether it is required when `company_equipment: true` remains **uncertain** (R05, R17 vs. R12, R13).
- **Section `e` (relocation)**: Whether it is required if **only** `support_requested: true` (R15) or **both** `cross_city_move` and `support_requested` (R02, R12) is **uncertain**.
- **Section `f` (access slot)**: Whether it is required when `normally_remote: true` (R07, R12) or only when `handover_method: "desk pickup"` (R20) is **uncertain**.
- **Section `x` (referral code)**: Whether it is required when `company_equipment: true` or `referral_code` is present is **untested** (R14, R20).

## Policy Constraints

- **At most two attributes** may influence a section’s inclusion (per policy), but some episodes (R02, R15) suggest **more than two** attributes may be involved.
- **Field accuracy** is critical: even if a section is correctly included, incorrect field values (e.g., `access_slot` in R04) will fail the task.

## Final Notes

This skill synthesizes overlapping rules from 20 episodes. Conflicts (e.g., section `e` conditions) remain unresolved due to insufficient evidence. Always validate field values and avoid duplicates. Further testing is needed to confirm rules for sections `d`, `e`, and `f`.
```