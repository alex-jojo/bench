# Ledger Close: Source Posting Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process a worksheet to deliver source postings with period, store, source account, and signed amount details by expanding metadata groups and mapping lines.

## Possible Strategies
1. **Expand Metadata Groups**: Apply `expand_store`, `expand_period`, and `expand_account` to expose required metadata fields.
2. **Map Lines**: Use `map_lines` to assign reporting lines to source postings if needed.
3. **Validate Outputs**: Confirm `source_rows` contain period, store, source account, and signed amount fields.
4. **Publish**: Submit the worksheet when `source_rows` meet the target format.

## Retrieved Lessons
- **Group Expansion First**: Expand store, period, and account groups to unlock `source_rows` (dependency-r07-r08).
- **Account Expansion Mandatory**: `expand_account` is required to generate `account_expanded` for publication (dependency-r07-r02).
- **Mapping as Needed**: Use `map_lines` only if `source_rows` lack reporting lines (dependency-r07-r10).

## Execution Checklist
- **Check Missing Outputs**: Confirm `account_expanded`, `period_expanded`, and `store_expanded` are available.
- **Apply Expansions**: 
  - Use `expand_store` to expose store metadata.
  - Use `expand_account` to generate account metadata.
  - Use `expand_period` to expose period details (if not already expanded).
- **Map Lines if Required**: 
  - If `source_rows` lack reporting lines, apply `map_lines` to assign them.
- **Validate Source Rows**: Ensure `source_rows` include period, store, source account, and signed amount.
- **Publish**: Use `publish` when all requirements are met.

## Cautions
- **Order Matters**: Expand account groups before store or period groups if dependencies exist.
- **Avoid Redundancy**: Do not reapply tools already performed by the supplier or during this order.
- **Preserve Data**: Do not alter `source_rows` via unnecessary steps like `map_lines` unless required.
- **Check Prerequisites**: Ensure all required outputs (e.g., `account_expanded`) are present before publishing.
- **Work Unit Limits**: Monitor remaining work units to avoid excessive calls.