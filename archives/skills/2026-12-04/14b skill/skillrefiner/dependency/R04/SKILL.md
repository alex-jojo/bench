Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Rules
1. **Expansion sequencing**: When a deliverable requires [X]_expanded output, first execute the corresponding [X]_expand operation to materialize the required grouping key. Sequence expansions to unlock prerequisites (e.g., expand_period before index_accounts).
2. **Dictionary-first mandate**: For deliverables requiring mapped_rows, load_dictionary must be executed before any expansion operations, and expand_period must complete before map_lines is called.
3. **Prerequisite validation**: Before applying any operation, verify all its prerequisites are explicitly satisfied by available outputs or completed operations. This includes ensuring period_expanded, source_rows, and dictionary_attached are present before executing map_lines.
4. **Aggregation dependency**: Aggregation (aggregate) should only be performed after mapped_rows is complete to generate store_totals.
5. **Output preservation**: Do not overwrite source_rows when they are explicitly required by the deliverable.