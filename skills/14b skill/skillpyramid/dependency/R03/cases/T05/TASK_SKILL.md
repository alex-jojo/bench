# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data mapping for deliverables requiring `mapped_rows` output by assigning reporting lines to original postings

## Possible Strategies
1. Expand necessary groups to unlock source_rows
2. Index accounts to establish mapping references
3. Apply line assignment to postings
4. Publish result when mapped_rows is available

## Retrieved Lessons
- **dependency-r03-r10** confirms that `expand_account`, `index_accounts`, and `expand_period` are prerequisites for `map_lines`
- **data-preparation-mapping-workflow** validates the sequential application of expansion, indexing, and mapping tools
- **dependency-r03-r06** demonstrates the critical sequence: dictionary attachment → account indexing → line mapping → publication
- **dependency-r03-r20** confirms that `expand_period` is required to unlock `source_rows` for mapping

## Execution Checklist
1. **Verify source_rows availability** via `inspect`:
   - If missing, apply `expand_period` to expose source_rows (required for mapping)
   - Confirm `source_rows` appears in available_outputs after expansion

2. **Expand account group** if `account_expanded` is missing:
   - Apply `expand_account` to unlock account-level data required for indexing

3. **Index accounts** using `index_accounts`:
   - This creates `account_index` needed for mapping line assignments
   - Confirm `account_index` appears in available_outputs

4. **Map lines to postings** using `map_lines`:
   - This produces the required `mapped_rows` output
   - Ensure all prerequisites (source_rows, account_index) are present before execution

5. **Publish result** when `mapped_rows` is available:
   - Use `publish` to submit the worksheet
   - Confirm terminal task success via environment feedback

## Cautions
- Never apply `map_lines` without first verifying `source_rows` and `account_index` are available
- Avoid redundant expansions (e.g., re-expanding `store` when already in starting_stock)
- Respect work unit limits: this sequence consumes 4 work units (3 expansions + 1 mapping)
- If `dictionary_attached` is required for indexing, ensure `load_dictionary` is applied first
- Publication will fail if `mapped_rows` is incomplete or prerequisites are unmet

Current observations and environment feedback always override this skill.