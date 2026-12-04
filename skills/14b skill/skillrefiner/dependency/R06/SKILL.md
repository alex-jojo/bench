---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
Rules:
1. Direct Expansion Rule: If the required output is account_expanded, period_expanded, or store_expanded, use the corresponding expand_* tool directly. Before expansion, verify no conflicting operations (e.g., map_lines, aggregate) have already been applied to the same group.

2. Dependency-First Execution: Determine the target output (e.g., account_index, mapped_rows, store_totals) first. Execute tools in dependency order: 
   - index_accounts (requires dictionary_attached) → map_lines (requires account_index) → aggregate (requires mapped_rows). 
   Skip unnecessary steps if the deliverable doesn't require derived outputs.

3. Prerequisite Validation: Before executing any processing tool, confirm all listed prerequisites are present in available_outputs. Specifically:
   - map_lines requires account_index
   - aggregate requires mapped_rows
   - index_accounts requires dictionary_attached

4. Pre-Publication Verification: Before calling publish, inspect available_outputs to confirm all required deliverable outputs are present and complete. Do not publish if any prerequisite for the deliverable is missing.

5. Resource Conservation: Reuse existing outputs from starting_stock or prior steps. Avoid redundant expansions, inspections, or mappings unless required by the deliverable's unique dependencies.
```