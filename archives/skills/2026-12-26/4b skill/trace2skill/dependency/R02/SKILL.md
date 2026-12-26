# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



**Key Workflow Steps**
1. Verify prerequisites (e.g., account index, dictionary) before expanding groups
2. Minimize calls by reusing existing outputs
3. Confirm required outputs (store_expanded, store_totals) after each tool call
4. Avoid premature expansions that void the candidate

**Checklist**
- [ ] Check available outputs before expanding
- [ ] Use existing mappings instead of redundant processing
- [ ] Validate outputs match target deliverables

## Prerequisite Checks
Before applying any tool, inspect the available_outputs to ensure all prerequisites are met. This prevents unnecessary tool calls that result in candidate voiding.

## Tool Order
Follow: load_dictionary → index_accounts → map_lines → aggregate. This sequence ensures mapping operations have complete contextual information and aggregation is performed only when required.

### Group Expansion
Expand period first, then store, then account groups to unlock required metadata.

### Resource Management
- Reuse available outputs like account_expanded and store_expanded
- Check prerequisites before applying operations
- Avoid redundant expansions if pre-expanded groups are available in starting_stock

## Reference Guide
For detailed processing sequences, see [workflow-patterns.md](references/workflow-patterns.md).


## Workflow steps

### Initial State Verification
- Use `inspect` to confirm available outputs and remaining resources before any processing

### Tool Selection
- Identify the exact tool that produces the required output (e.g., `load_dictionary` for `dictionary_attached`)

### Publishing
- Publish immediately after achieving the required output, ensuring no redundant steps

## File references/workflow-patterns.md

## Workflow Patterns
### Correct Sequence
1. expand_account
2. index_accounts
3. expand_period
4. expand_store
5. map_lines
6. aggregate

### Prerequisite Checks
- Always inspect available_outputs before applying tools
- Verify required inputs exist before calling map_lines
- Use aggregate for store_totals, not map_lines

