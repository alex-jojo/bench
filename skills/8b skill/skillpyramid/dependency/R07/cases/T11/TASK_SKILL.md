# Source Posting Expansion for Detailed Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows with detailed posting metadata (period, store, source account, signed amount) from base worksheet and period_expanded inputs within resource constraints.

## Possible Strategies
1. Expand account group first to unlock store expansion dependency (per dependency-r07-r13)
2. Load dictionary to enable account mapping (dependency-r07-r06)
3. Index accounts to create mapping relationships (dependency-r07-r07)
4. Map lines to assign reporting details (dependency-r07-r20)
5. Validate output format before publishing

## Retrieved Lessons
- **Account-Store Dependency**: Store expansion requires account expansion (dependency-r07-r13)
- **Dictionary Requirement**: Dictionary attachment is prerequisite for account mapping (dependency-r07-r06)
- **Mapping Sequence**: Indexing must precede line mapping (dependency-r07-r07)
- **Output Validation**: Publication requires exact source_rows format (dependency-r07-r20)

## Execution Checklist
1. **Check Prerequisites**: Confirm period_expanded is available (already in starting_stock)
2. **Expand Account**: Use `expand_account` (1 call, 1 work unit)
3. **Load Dictionary**: Use `load_dictionary` (1 call, 1 work unit)
4. **Index Accounts**: Use `index_accounts` (1 call, 1 work unit)
5. **Map Lines**: Use `map_lines` (1 call, 1 work unit)
6. **Validate Output**: Inspect worksheet for required fields (free action)
7. **Publish**: Submit worksheet if source_rows meets requirements (1 call, 0 work units)

## Cautions
- Expanding groups without required prerequisites voids the order
- Limited to 4 calls and 2 work units (use work units for processing)
- Avoid redundant operations (e.g., expanding already expanded groups)
- Publication requires exact source_rows format with period, store, source account, and signed amount
- If mapping fails, check dictionary attachment and account indexing status