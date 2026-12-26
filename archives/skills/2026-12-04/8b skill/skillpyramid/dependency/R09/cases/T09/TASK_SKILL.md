# Source Posting Processing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process source postings to deliver one original posting per row with its period, store, source account, and signed amount by expanding group hierarchies, mapping lines, and validating outputs.

## Possible Strategies
1. Expand account, period, and store groups using the `expand-group` skill to expose dimensional data
2. Load the account dictionary to enable mapping between source accounts and reporting lines
3. Map lines to associate postings with dimensional data (period, store, source account)
4. Verify mapped output contains required fields before publication

## Retrieved Lessons
- Use `expand-group` for account/period/store expansion (expand_account, expand_period, expand_store)
- Load dictionary (`load_dictionary`) as prerequisite for mapping
- Map lines (`map_lines`) to attach dimensional data to source postings
- Verify outputs via `inspect` before finalizing

## Execution Checklist
1. **Confirm missing outputs**: Use `inspect` to verify absence of `account_expanded`, `period_expanded`, `store_expanded`, and `dictionary_attached`
2. **Expand groups**: 
   - Apply `expand-group` for account group → produces `account_expanded`
   - Apply `expand-group` for period group → produces `period_expanded`
   - Apply `expand-group` for store group → produces `store_expanded`
3. **Load dictionary**: Use `load_dictionary` to attach account dictionary (produces `dictionary_attached`)
4. **Map lines**: Execute `map_lines` to assign reporting lines to postings (produces `mapped_rows`)
5. **Verify mapping**: Confirm `mapped_rows` contains period, store, source account, and signed amount fields
6. **Publish**: Submit worksheet via `publish` when all required outputs are present

## Cautions
- Missing prerequisites (e.g., missing dictionary) will void processing
- Single-use operations require strict ordering to avoid irreversible failures
- Verify output format matches exact delivery requirements (period, store, source account, signed amount)
- Do not perform redundant expansions already handled by supplier
- Limited to 5 calls and 3 work units - optimize operation sequence carefully