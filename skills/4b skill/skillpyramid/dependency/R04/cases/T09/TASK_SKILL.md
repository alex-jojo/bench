# Ledger Source Posting Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the worksheet to expand store, account, and period groups, map lines, and publish source_rows containing period, store, source account, and signed amount details.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Expand store, account, and period groups in sequence
3. Map lines to assign reporting lines
4. Publish when all required outputs are materialized

## Retrieved Lessons
- **Group Expansion Sequence**: Expand store → account → period to generate required expanded outputs (group-expansion-for-publication)
- **Dictionary Loading**: Load the account dictionary before mapping (dependency-r04-r07)
- **Publication Requirements**: Ensure source_rows are present with period, store, account, and signed amount (dependency-r04-r08)

## Execution Checklist
- [ ] Load the account dictionary (`load_dictionary`) to enable mapping
- [ ] Expand store group (`expand_store`) to materialize store_expanded
- [ ] Expand account group (`expand_account`) to materialize account_expanded
- [ ] Expand period group (`expand_period`) to materialize period_expanded
- [ ] Map lines (`map_lines`) to assign reporting lines using the dictionary
- [ ] Publish (`publish`) when source_rows contain required details

## Cautions
- Ensure dictionary is loaded before mapping to avoid missing prerequisites
- Maintain expansion order (store → account → period) for dependent outputs
- Verify source_rows include period, store, account, and signed amount before publication
- Single-use operations (e.g., aggregate) cannot be reapplied after failure
- Current observations override this skill's steps

Current observations and environment feedback always override this skill.