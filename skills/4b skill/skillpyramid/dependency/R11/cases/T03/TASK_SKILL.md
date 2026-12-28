# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account to generate the required output `mapped_rows` for successful publication.

## Possible Strategies
1. **Load the account dictionary** to attach it to the workbook.
2. **Index accounts** to link source accounts to supplier record keys.
3. **Expand the period group** to enable mapping of reporting lines to postings.
4. **Apply the `map_lines` tool** to assign reporting lines to original postings.
5. **Publish** the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Apply `map_lines` directly to produce `mapped_rows` after prerequisite steps.
- **dependency-r11-r17**: `map_lines` must follow `index_accounts` to assign reporting lines to source accounts.

## Execution Checklist
1. **Load the account dictionary** (`load_dictionary`) to attach the supplier's account dictionary.
2. **Index accounts** (`index_accounts`) to build the account index (`account_index`).
3. **Expand the period group** (`expand_period`) to enable mapping of reporting lines to postings.
4. **Apply `map_lines`** to assign reporting lines to original postings, producing `mapped_rows`.
5. **Publish** the worksheet using `publish` once `mapped_rows` is available in `available_outputs`.

## Cautions
- Ensure the **account dictionary is loaded** before indexing accounts, as missing data will prevent `index_accounts` from functioning.
- **Do not reapply tools** once used, as it voids the candidate and ends the order.
- **Verify** that `mapped_rows` is present in `available_outputs` before publishing.
- If `dictionary_attached` is missing, explicitly call `load_dictionary` to attach the account dictionary.
- The **order of expansions** (e.g., period before account) may affect success, but the trajectory confirms period expansion precedes mapping.

Current observations and environment feedback always override this skill.