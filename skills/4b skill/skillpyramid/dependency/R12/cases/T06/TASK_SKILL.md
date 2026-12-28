# Ledger Close: Period-Store-Aggregate

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial worksheet aggregation to deliver signed totals per period, store, and reporting line using available tools and starting stock.

## Possible Strategies
1. Expand period group to unlock period-level metadata.
2. Expand store group to resolve store-specific context.
3. Load account dictionary to map source accounts to reporting lines.
4. Map reporting lines to source postings.
5. Aggregate data by period/store/reporting line to produce store_totals.
6. Publish results when all deliverables are validated.

## Retrieved Lessons
- **workflow-driven-deliverable-resolution**: Sequential processing of expand_period → expand_store → load_dictionary → map_lines → aggregate → publish ensures required outputs (period_expanded, store_expanded, dictionary_attached, mapped_rows, store_totals) are generated.
- **dependency-r12-r08**: Period and store expansions are required to resolve grouping keys for publication.
- **dependency-r12-r06**: Mapping requires dictionary loading and indexing, which are already provided in starting stock.

## Execution Checklist
1. **Expand period group** (`expand_period`) to materialize period-level metadata (required for aggregation).
2. **Expand store group** (`expand_store`) to resolve store-specific context (required for reporting line mapping).
3. **Load account dictionary** (`load_dictionary`) to attach supplier account definitions (pre-requisite for mapping).
4. **Map reporting lines** (`map_lines`) to source postings using the loaded dictionary.
5. **Aggregate data** (`aggregate`) by period/store/reporting line to produce `store_totals`.
6. **Publish** (`publish`) when worksheet contains `store_totals` and meets deliverable criteria.

## Cautions
- Do not reuse `expand_period` or `expand_store` if already applied (voids candidate).
- Ensure `load_dictionary` is completed before `map_lines`.
- Verify `store_totals` is present in available_outputs before publishing.
- Limited work units (6) require minimal steps; avoid redundant operations.
- Publication is only valid when all prerequisites (period_expanded, store_expanded, mapped_rows) are satisfied.