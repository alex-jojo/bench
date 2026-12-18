# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `source_rows` containing one original posting per row with period, store, source account, and signed amount for ledger closing tasks.

## Possible Strategies
1. Load account dictionary and index accounts to establish foundational data
2. Expand store and account groups (period already expanded in starting_stock)
3. Verify source_rows availability through inspection
4. Publish when worksheet meets deliverable requirements

## Retrieved Lessons
- Use `load_dictionary` and `index_accounts` for foundational setup
- Expand groups in period → store → account sequence
- Avoid redundant operations that void candidates
- Confirm outputs in `available_outputs` before publication

## Execution Checklist
1. **Check Prerequisites**: Confirm `dictionary_attached` and `account_index` are missing (they are in initially_missing_outputs)
2. **Load Dictionary**: Apply `load_dictionary` to attach account dictionary
3. **Index Accounts**: Apply `index_accounts` to create account index
4. **Expand Store**: Apply `expand_store` to open store group
5. **Expand Account**: Apply `expand_account` to unlock account details
6. **Inspect Outputs**: Use `inspect` to verify `source_rows` appears in `available_outputs`
7. **Publish**: Submit worksheet for delivery when `source_rows` is confirmed

## Cautions
- Requires 2 work units and 4 calls
- Fails if any prerequisite (dictionary, index) is already applied
- Must follow group expansion order: period (already expanded) → store → account
- Verify `source_rows` exists before publication to avoid voiding the candidate
- Do not perform unnecessary expansions like `period_expanded` since it's already in starting_stock

Current observations and environment feedback always override this skill.