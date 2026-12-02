---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Core Rules:**
1. **Prerequisite Validation Mandatory:** Before applying any processing tool, inspect available_outputs to confirm all required inputs are present (e.g., `account_index` must precede `map_lines`, `expand_account` must precede `expand_period`/`expand_store`).  
2. **Expansion Sequence Dependency:** `expand_account` must be executed before any other expansion operations (expand_period, expand_store), and its output `account_expanded` must be present before attempting to publish.  
3. **Targeted Expansion & Immediate Publication:** For [Entity] handoff tasks, expand the corresponding [Entity] group using `expand_[entity]` to produce [entity]_expanded **only if** prerequisites are met, then publish immediately. No other operations are required.  
4. **Reuse Existing Outputs:** If the required output is present in starting_stock (e.g., `dictionary_attached` for `account_index`), apply the corresponding operation directly without prior expansions/mappings.  
5. **Output Integrity Check Before Publication:** Verify all deliverable-dependent outputs (source_rows, account_index, store_totals) exist and have not been replaced by subsequent operations. Block publication if any required output was invalidated.