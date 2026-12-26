---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always inspect worksheet before expanding groups to confirm exposure status. Verify dictionary_attached exists before index_accounts. Execute tools in this sequence: load_dictionary → index_accounts → expand_account → expand_period → expand_store → map_lines → aggregate. Check for source_rows before map_lines, store_totals before publish. Follow grouping hierarchy: expand account > period > store. Prioritize required outputs (source_rows, store_totals, mapped_rows) in processing order. Avoid reapplying single-use operations once executed. Ensure aggregate is called before publish.

Expand period group first, then account group, then store group. Always check for existing outputs like account_index and dictionary_attached before performing new operations. Publish only when the worksheet meets the deliverable requirements.

Inspect the worksheet to identify available outputs and required operations. Load the account dictionary as the critical output. Perform only the minimal required processing: expand accounts/stores if needed, map lines, and aggregate when required.


## Expansion Order Patterns

Always expand parent groups before child groups. Account expansion must occur before store or period expansions. See references/expansion-patterns.md for detailed sequences.