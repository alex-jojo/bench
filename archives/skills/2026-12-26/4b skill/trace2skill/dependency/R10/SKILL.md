---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always inspect available_outputs and previously performed operations before calling any tool. Verify required outputs like `dictionary_attached`, `period_expanded`, and `store_expanded` exist before applying related operations. Ensure `load_dictionary` is called before `index_accounts`. Follow tool dependency order: load dictionary → index accounts → expand stores → expand accounts → expand periods → map lines → aggregate → publish. Skip tools already present in available_outputs. After each expansion step, inspect the worksheet to confirm exposure status and input readiness. Delay complex operations like `map_lines` until necessary expansions are completed and inputs are confirmed.

Follow this sequence: load_dictionary → index_accounts → map_lines → aggregate → publish. DO NOT skip dictionary loading. Failure to attach the dictionary prevents mapping tool usage. Expand store > period > account groups first. Verify available outputs (source_rows, account_index) before publishing. Avoid redundant expand_* operations unless explicitly required.

Check that dictionary_attached, account_expanded, period_expanded, store_expanded, and mapped_rows are present before publishing. Do not apply any processing after the base worksheet has been fully processed. Publish only when the worksheet meets the requested deliverable. Avoid unnecessary processing steps that consume work units.

### Workflow Steps
1. Apply `load_dictionary` directly to achieve the required output
2. Check for `dictionary_attached` completion
3. Publish immediately upon achieving the target output

### Priority Rules
- Focus on required outputs (e.g., `dictionary_attached`)
- Always reuse base_worksheet and store_expanded when possible
- Leverage pre-expanded account, period, and store groups from the worksheet
