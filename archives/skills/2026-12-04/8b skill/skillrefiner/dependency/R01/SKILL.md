workflow-dependency

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Group Expansion Sequence**: Expand period/store/account groups in sequence only when deliverable requires grouping keys. Verify dictionary_attached before expand_account (Cluster 100 guardrail). Chain expansions to materialize required outputs without unnecessary operations.
2. **Account Foundation**: Call expand_account before any account-specific processing (index_accounts/publication). This must occur after period/store expansion and only if dictionary_attached is confirmed (Cluster 2 + 100).
3. **Dictionary Prerequisite**: load_dictionary must precede map_lines in all workflows producing mapped_rows/store_totals. Inspect for dictionary_attached before mapping/aggregation (Cluster 0 + 101).
4. **Critical Checks**: Mandatory inspect step before map_lines/aggregate to verify source_rows and dictionary_attached. Avoid assuming starting_stock contains source_rows (Cluster 101).
5. **Publication Guardrail**: Aggregation/publication requires dictionary_attached and proper grouping expansions. Do not publish without validated deliverable outputs (Cluster 102).

### Failure Prevention
- Prevent store expansion without prior account/period expansion
- Block expand_account without dictionary_attached
- Disallow reapplying index_accounts when account_index exists
- Ensure account_expanded is generated after period/store expansions
- Reject aggregation without mapped_rows