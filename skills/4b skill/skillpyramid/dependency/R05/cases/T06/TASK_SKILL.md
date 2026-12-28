# Ledger Close: Period-Store-Reporting Line Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process financial worksheets to deliver signed totals per period, store, and reporting line using minimal calls and resources.

## Possible Strategies
1. **Load the account dictionary** to enable mapping and indexing.
2. **Expand period and store groups** to unlock grouping logic for aggregation.
3. **Aggregate totals** using the `aggregate` tool with period and store as grouping keys.
4. **Publish** the final worksheet once the required output (`store_totals`) is generated.

## Retrieved Lessons
- **`load_dictionary` is mandatory** to attach the account dictionary, as missing it causes publication failures (dependency-r05-r08).
- **Expanding period and store groups** is sufficient to generate `store_expanded` and enable aggregation (dependency-r05-r08).
- **`aggregate` produces `store_totals`** when grouped by period and store (dependency-r05-r08).

## Execution Checklist
1. **Check for `dictionary_attached`**: If missing, call `load_dictionary` (1 work unit).
2. **Expand period group** using `expand_period` (1 work unit).
3. **Expand store group** using `expand_store` (1 work unit).
4. **Aggregate** using `aggregate` (1 work unit) to produce `store_totals`.
5. **Publish** using `publish` (0 work units) once `store_totals` is confirmed.

## Cautions
- **Avoid redundant expansions**: Do not re-expand `account` if `account_expanded` is already in starting stock.
- **Resource constraints**: Ensure no more than 6 work units are used (4 required for this workflow).
- **Publication validation**: Confirm `store_totals` meets the "signed totals per period, store, and reporting line" criteria before publishing.
- **Single-use processing**: Once a tool is applied, it cannot be reused (e.g., `aggregate` once).

Current observations and environment feedback always override this skill.