---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Group Expansion Requirements
1. **Account Expansion**: If deliverable requires `account_expanded`, execute `expand_account` (Trace R05/R01). No alternatives tested.
2. **Period Expansion**: If deliverable requires `period_expanded`, execute `expand_period` (Trace R05/R02). No alternatives tested.
3. **Store Expansion**: If deliverable requires `store_expanded`, execute `expand_store` (Trace R05/R03). No alternatives tested.

### Prerequisite Dependencies
4. **Source Rows**: If `source_rows` is missing from starting_stock, execute `expand_store` before `map_lines` (Trace R05/R05). `source_rows` is mandatory for `map_lines` (Trace R05/R15).
5. **Account Index**: If `account_index` is missing, execute `index_accounts` before `load_dictionary` (Trace R05/R06). `load_dictionary` requires `account_index` (Trace R05/R12).
6. **Mapping**: `map_lines` requires `source_rows` (Trace R05/R15). `aggregate` requires `mapped_rows` (Trace R05/R17).

### Publication Requirements
7. **Dictionary Attached**: Publication requires `dictionary_attached` (Trace R05/R19). If deliverable is `dictionary_attached`, execute `load_dictionary` (Trace R05/R04).
8. **Store Expanded**: Deliverables requiring `store_expanded` must execute `expand_store` (Trace R05/R18). `store_expanded` is never generated without `expand_store`.

### Terminal Acceptance
9. **Publish**: Only valid if all deliverable outputs are present (e.g., `store_totals`, `mapped_rows`, `dictionary_attached`). Publication voids if prerequisites are unmet (e.g., missing `dictionary_attached` in R05/R19).

### Rejected Operations
10. **Invalid Expansion**: Expanding unexposed groups (e.g., `expand_period` in R05/R11) causes irreversible void. Ensure group exposure before expansion.
11. **Missing Prerequisites**: Operations like `load_dictionary` (R05/R12) or `index_accounts` (R05/R14) fail without required inputs (e.g., `account_index` or `dictionary_attached`).

### Unresolved Conflicts
- **Alternative Expansions**: No evidence confirms if `expand_account` or `expand_period` could generate `source_rows` (Trace R05/R05). Assume `expand_store` is mandatory unless `source_rows` is in starting_stock.
- **Dictionary Order**: Unclear if `load_dictionary` could precede `index_accounts` (Trace R05/R12). Rule assumes `account_index` must precede `load_dictionary`.
