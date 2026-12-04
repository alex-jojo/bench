# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process a worksheet to deliver original postings with period, store, source account, and signed amount details by unlocking `source_rows` through group expansions and prerequisite validation.

## Possible Strategies
1. Validate dictionary attachment prerequisite
2. Expand account/period/store groups in sequence
3. Verify source_rows output availability
4. Publish deliverable when requirements are met

## Retrieved Lessons
- Group expansion sequence requires dictionary attachment (dependency-r08-r08)
- Validate expansions before unlocking outputs (group-expansion-and-prerequisite-validation)
- Account/store expansion enables mapping operations (dependency-r08-r10)
- Mapping ensures deliverable compliance (dependency-r08-r20)

## Execution Checklist
1. **Inspect** worksheet to confirm `dictionary_attached` is present. If missing:
   - Execute `load_dictionary` to attach the account dictionary (required for group expansions)
2. **Expand groups** in sequence:
   - Execute `expand_period` to unlock period-related data
   - Execute `expand_account` to unlock account-related data
   - Execute `expand_store` to unlock store-related data
3. **Verify** that `source_rows` appears in `available_outputs` after all expansions
4. **Publish** worksheet when `source_rows` is available and meets deliverable requirements

## Cautions
- Dictionary attachment must precede all group expansions
- Avoid redundant processing that voids candidates
- Monitor work_units to prevent failed operations (max 3 available)
- Publication must occur only after `source_rows` is fully materialized

Current observations and environment feedback always override this skill.