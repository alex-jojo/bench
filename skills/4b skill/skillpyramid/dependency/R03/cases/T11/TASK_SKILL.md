# Generate Source Postings with Expansions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source postings with period, store, source account, and signed amount details by expanding account and period groups, loading the dictionary, and mapping lines.

## Possible Strategies
1. Expand account and period groups to materialize required outputs.
2. Load the account dictionary to enable mapping.
3. Map lines to assign reporting lines to original postings.
4. Publish when all required outputs are present.

## Retrieved Lessons
- **tool-driven-output-generation**: Apply tools in sequence (expand_store → expand_account → expand_period → load_dictionary → map_lines → publish) to generate required outputs.
- **dependency-r03-r09**: Load dictionary after store_expanded is available to attach the account dictionary.
- **dependency-r03-r01**: Expand account and period groups to unlock source_rows and enable publication.

## Execution Checklist
1. **Expand account group** (`expand_account`) to generate `account_expanded`.
2. **Expand period group** (`expand_period`) to generate `period_expanded`.
3. **Load dictionary** (`load_dictionary`) to attach the account dictionary (`dictionary_attached`).
4. **Map lines** (`map_lines`) to assign reporting lines to original postings, producing `mapped_rows`.
5. **Publish** (`publish`) when `source_rows` are present with period, store, account, and signed amount details.

## Cautions
- Ensure `expand_account` and `expand_period` are applied before loading the dictionary.
- Verify work units are sufficient for all operations.
- Avoid reapplying tools that have already been used (single-use rule).
- If `publish` fails, check that all required outputs (`source_rows`, `dictionary_attached`, etc.) are present.
- If `expand_account` or `expand_period` fail, reevaluate prerequisites or alternative tools.