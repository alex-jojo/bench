# Ledger Close per Period

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial Ledger Processing: Generate period-specific totals for store and reporting line delivery.

## Possible Strategies
1. **Expand Account, Period, and Store Groups**: Required to materialize necessary outputs for mapping and aggregation.
2. **Map Reporting Lines**: Assign lines to source accounts using the attached dictionary.
3. **Aggregate Totals**: Generate store_totals via aggregation after mapping.
4. **Publish**: Submit the worksheet when store_totals is available.

## Retrieved Lessons
- **Account Expansion Required**: `expand_account` is mandatory for publication (dependency-r09-r18).
- **Sequence Validation**: `load_dictionary → map_lines → aggregate → publish` confirms valid workflow (dependency-r09-r07).

## Execution Checklist
1. **Expand Account Group**: Call `expand_account` to generate `account_expanded` (required for publication).
2. **Expand Period Group**: Call `expand_period` to create `period_expanded`.
3. **Expand Store Group**: Call `expand_store` to generate `store_expanded`.
4. **Map Reporting Lines**: Use `map_lines` to assign lines to source accounts (requires `dictionary_attached`).
5. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` (requires `mapped_rows`).
6. **Publish**: Submit the worksheet via `publish` when `store_totals` is available.

## Cautions
- **Single-Use Operations**: Once applied, operations cannot be reused. Missing prerequisites invalidate steps.
- **Publication Finality**: `publish` ends the order immediately upon success.
- **Resource Constraints**: Limited work units (5) and release candidates (1) require efficient step ordering.
- **Order Sensitivity**: `expand_account` must precede `map_lines`; `aggregate` depends on `mapped_rows`.

Current observations and environment feedback always override this skill.