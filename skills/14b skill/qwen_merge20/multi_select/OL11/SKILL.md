

```markdown
# Onboarding Letter Section Inclusion Skill

## Application Procedure
1. **Always include** sections **a** (Position & Start Date) and **b** (Contact Info).
2. **Include section c** (Training Details) if `cohort_training` is **true**.
3. **Include section e** (Relocation Info) if `cross_city_move` is **true** (uncertain if `support_requested` also influences this).
4. **Include section f** (Access Slot) if `normally_remote` is **true** or `access_slot` is specified in the reference (conflicting rules exist; verify both conditions).
5. **Include section d** (Handover Method & Date) if `company_equipment` is **true** or `handover_method` is specified in the reference.
6. **Exclude section x** (Referral Code) if `support_requested` is **true** and `cross_city_move` is **false** (tested in R10).

## Conditional Rules
- **Field Accuracy**: All field values must match the work order's reference data exactly. A single incorrect field (e.g., `access_slot` in R04) invalidates the task.
- **Section e**: Required when `cross_city_move` is **true** (R03, R17). Uncertain if `support_requested` affects this (R09 vs. R17).
- **Section f**: Required when `normally_remote` is **true** (R01, R12) or `access_slot` is specified (R08). Conflicting rules exist; prioritize reference data presence.
- **Section d**: Required when `company_equipment` is **true** (R06, R18) or `handover_method` is specified (R07).
- **Section x**: Excluded when `support_requested` is **true** and `cross_city_move` is **false** (R10). Not required in other tested cases (R14).

## Unresolved Cases
- **Section e**: Uncertain if `support_requested` alone or in combination with `cross_city_move` triggers inclusion (R09 vs. R17).
- **Section f**: Conflicting rules between `normally_remote` (R01) and `access_slot` presence (R08). No definitive policy confirmed.
- **Section x**: No evidence confirms if it is required when `normally_remote` is **false** or `cross_city_move` is **true** (R10 vs. R14).

## Policy Compliance
- Sections are included based on **up to two attributes** per policy. Avoid duplicates (R07) and ensure all required sections are written **once** with correct fields.
- **Task Success**: Requires all required sections with accurate fields. A failed submission (e.g., R04) indicates at least one incorrect field or missing section.
```

### Notes
- This skill synthesizes overlapping rules from 20 sources, resolving conflicts where possible and highlighting unresolved ambiguities.
- Field accuracy and conditional dependencies (e.g., `cross_city_move`, `normally_remote`) are critical to task success.