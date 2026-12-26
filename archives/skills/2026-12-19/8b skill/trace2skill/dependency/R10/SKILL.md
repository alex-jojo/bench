---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Critical Workflow Steps
1. **Inspect first**: Always use `inspect` to verify available_outputs before processing
2. **Follow expansion hierarchy**: Expand outermost groups first (store → period → account)
3. **Load dictionary first**: Ensure `dictionary_attached` exists before `index_accounts`
4. **Build foundations**: Create `account_index` before expanding accounts
5. **Process in order**: Map lines (`map_lines`) after expansions, then aggregate (`aggregate`)

### Prerequisite Checklist
- Confirm `dictionary_attached` exists before mapping
- Validate `account_index` is present before `expand_account`
- Ensure group expansions match required outputs
- Never apply operations with missing prerequisites
- Avoid redundant operations - check starting_stock first
- Handle irreversible steps (index_accounts, aggregate) with caution

### Execution Sequence
1. Load dictionary (`load_dictionary`) 
2. Expand groups (`expand_account`, `expand_period`, `expand_store`) 
3. Create index (`index_accounts`) 
4. Map lines (`map_lines`) 
5. Aggregate (`aggregate`) 

### Validation Checkpoints
- Verify presence of 'account_expanded' output before publishing
- Confirm all deliverables are generated through inspection
- Ensure tool sequences: expand_account → index_accounts → map_lines → aggregate

### Tool Alignment
- Match tool calls to exact output requirements (e.g., use `map_lines` for mapping, ensure `source_rows` is explicitly generated)
- Never assume outputs are available unless explicitly produced by a tool in the processing sequence

> ⚠️ DO NOT assume outputs are available unless explicitly produced by a tool in the processing sequence. Always validate availability through `inspect` before critical operations.
