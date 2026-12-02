

## Deliverable Verification
Before publishing, confirm:
- The worksheet contains the exact required output (e.g., `mapped_rows` or `store_totals`)
- No intermediate steps are needed for the deliverable
- Resources (work_units) are sufficient for final validation
- Use `inspect` to verify `available_outputs` matches deliverable requirements

## Redundancy Avoidance
Skip operations if:
- The required output is already in starting_stock
- The operation would overwrite existing outputs
- The deliverable is already satisfied by current `available_outputs`
- Check `available_outputs` before applying any processing step

## Prerequisite Validation
Always inspect available outputs and operation prerequisites before executing any tool. Use `inspect` to confirm required inputs are present and no prior operations have voided the candidate. For example:
- `map_lines` requires `source_rows` and `account_index`
- `aggregate` requires `mapped_rows`
- `expand_store` must precede `map_lines`

## Processing Sequence Rules
For deliverables requiring `store_totals`:
1. Expand groups in this order: `expand_account` → `expand_period` → `expand_store`
2. Map lines (`map_lines`) after expansion
3. Aggregate only after successful mapping

For `mapped_rows` deliverables:
1. Ensure `source_rows` and `account_index` are available
2. Execute `map_lines` directly
