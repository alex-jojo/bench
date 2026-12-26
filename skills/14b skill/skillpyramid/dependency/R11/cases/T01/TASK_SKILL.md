# Account Index Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by mapping source accounts to supplier record keys using minimal processing steps.

## Possible Strategies
1. Directly apply `index_accounts` if the worksheet already contains the required dictionary data
2. First load the account dictionary using `load_dictionary` if it's missing, then apply `index_accounts`
3. Verify the generated `account_index` matches the required format before publishing

## Retrieved Lessons
- **dependency-r11-r04**: When the deliverable is `account_index`, the `index_accounts` tool must be applied directly to generate the output. This was successfully used in trajectory R04 without prior expansions.
- **dependency-r11-r12**: The `index_accounts` tool may require the `dictionary_attached` state to succeed, as shown by the failure in trajectory R12 when this prerequisite was missing.
- **dependency-r11-r07**: When producing `account_index`, ensure no prerequisites are missing and monitor work units to prevent exhaustion.

## Execution Checklist
1. **Inspect** the worksheet to confirm the presence of `dictionary_attached` in available_outputs
   - If missing, call `load_dictionary` to attach the account dictionary (uses 1 work unit)
2. Apply `index_accounts` to generate the `account_index` output (uses 1 work unit)
3. Verify that `account_index` is present in available_outputs
4. Use `publish` to submit the worksheet when the required output is confirmed

## Cautions
- Avoid redundant expansions like `expand_account` or `map_lines` unless explicitly required for the deliverable
- Ensure `dictionary_attached` is present before calling `index_accounts` to avoid irreversible failure
- Monitor work units to ensure sufficient resources for both loading the dictionary (if needed) and indexing accounts
- Do not assume the dictionary is already attached; always check available_outputs first

Current observations and environment feedback always override this skill.