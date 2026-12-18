---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Core Execution Requirements
1. **State Awareness**: Always inspect available_outputs via `inspect` before tool execution. Verify source_rows exists before map_lines, ensure dictionaries are in starting_stock before load_dictionary, and confirm outputs are missing before applying single-use operations like index_accounts.

2. **Dependency Sequencing**: 
- Expand accounts before stores, periods only when explicitly needed
- Validate prerequisite groups (e.g., account_expanded) before store_expanded
- Aggregate only after all dependencies resolve

3. **Failure Resilience**: 
- Retry from last valid state after irreversible actions
- Avoid premature expansions that don't directly contribute to deliverables
- Prevent reprocessing of existing outputs (e.g., account_index in starting_stock)

### Workflow Steps
1. **Load Dictionary**: Use `load_dictionary` before `map_lines` to ensure mapping context.
2. **Expand Groups**: Expand account, period, and store groups in that order to materialize necessary keys.
3. **Index Accounts**: Use `index_accounts` to build batch indexes.
4. **Map Lines**: Only after prerequisites are met, use `map_lines` to assign reporting lines.
5. **Aggregate**: Final step using `aggregate` to produce `store_totals`.

### Critical Checks
- Always inspect available outputs with `inspect` before tool calls.
- Validate prerequisites (e.g., dictionary loaded) before invoking tools.
- Follow sequence: dictionary → expansion → indexing → mapping → aggregation.

### Core Workflow Principles
- **Verify prerequisites first**: Check `inspect` for critical outputs like `dictionary_attached` and `base_worksheet` before mapping/expanding
- **Direct expansion strategy**: Expand only groups directly tied to deliverables (e.g., `store_expanded` for store totals) and apply outermost expansions first
- **Sequential validation**: After each operation (e.g., `expand_store`), use `inspect` to confirm prerequisites are met before proceeding
- **Minimal call execution**: Perform only necessary operations - if `store_expanded` is available, skip redundant expansions/mappings
- **Immediate publication**: Submit worksheet as soon as `mapped_rows` or `store_totals` meet deliverable requirements

### Critical Dependency Patterns
1. **Prerequisite checks**: Verify `account_index`, `dictionary_attached`, and `source_rows` exist before using `map_lines`. Confirm `mapped_rows` completeness before `publish`.
2. **Tool sequence**: Use `index_accounts` → `load_dictionary` → `map_lines` for input availability. Expand groups (`expand_store` → `expand_period` → `expand_account`) before mapping to avoid redundancy.
3. **Output validation**: Always inspect `available_outputs` after actions to confirm required inputs. Avoid applying processing if outputs already exist or prerequisites are missing.

### Best Practices
- **Expand outermost groups first**: Open store groups before period/account groups to enable downstream processing.
- **Publish immediately**: Submit the worksheet as soon as critical outputs like `mapped_rows` are available to conserve work units and prevent conflicts.

**Warning**: Skipping these steps causes failed mappings, incomplete deliveries, or unnecessary processing.
