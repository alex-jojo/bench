---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
Revised rules:
1. **Prerequisite validation mandatory**: Before applying any processing tool, verify all required inputs (as documented in the tool's description) are present in available_outputs. If missing, defer the operation until dependencies are satisfied.

2. **Minimal sequence prioritization**: When deliverables require mapped_rows, first verify availability of source_rows and account_index. If missing, perform expand_period (if source_rows missing) and index_accounts (if account_index missing) before executing map_lines.

3. **Expansion sequencing**: Before publication, ensure all required grouping expansions (expand_store, expand_period, expand_account) have been performed to materialize necessary outputs in available_outputs. Index_accounts or load_dictionary must complete before expand_period.

4. **Reuse existing data**: Leverage pre-existing expanded groups (account/period/store) to bypass unnecessary expansion steps. Prioritize checking available_outputs before performing expansions or transformations.
```