---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Pre-Operation Checks
- Always verify operation status using `inspect` before applying any tool
- Check `available_outputs` to confirm required outputs exist before publishing
- Verify `dictionary_attached` status before using account mappings
- Ensure `account_index` is available before expanding accounts
- Confirm `account_expanded` is present in `available_outputs` before attempting publish

### Required Tool Sequence
1. Always start with `expand_store` to open store groups
2. Then use `expand_account` to open account groups
3. Next apply `expand_period` to open period groups
4. Load dictionary with `load_dictionary`
5. Apply `map_lines` for reporting line assignments
6. Finally use `aggregate` to produce store_totals

### Key Steps
- Apply only the processing needed for the required output (e.g., `expand_period` when period grouping is needed)
- Publish immediately when the required output is achieved
- Validate tool dependencies: expand accounts/periods before aggregation/mapping
- Avoid redundant expansions unless explicitly required by the target output

### Efficiency
- Use minimum required steps (load_dictionary → map_lines → publish) unless aggregation is explicitly needed.
- Avoid reusing operations already performed or irrelevant to the task.
- Complete preprocessing (expand, map, aggregate) before submission.

### Redundancy Avoidance
Only use tools that directly contribute to the final output. Do not perform operations that have no impact on the requested deliverable.

### Output Validation
Validate that source_rows is available after group expansion. Always check available_outputs before applying new processing.

### Prerequisite Checks
Verify all prerequisites exist before applying operations. Reuse account_index and store_expanded from starting stock to minimize calls.
