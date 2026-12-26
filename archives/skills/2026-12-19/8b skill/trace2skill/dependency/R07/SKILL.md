---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Critical Workflow Principles
- **Targeted Tool Application**: Use specific tools (e.g., `expand_period` for `period_expanded`) that directly produce required outputs.
- **Prerequisite Verification**: Confirm all inputs for a tool are available before execution; expand outermost groups first to fulfill dependencies.
- **Output Completeness**: Validate critical outputs (e.g., `store_expanded`) exist in `available_outputs` before publishing.
- **Minimize Operations**: Perform only missing steps needed for deliverables; prioritize single-step processing (e.g., `index_accounts` without redundant expansions).
- **Early Publishing**: Submit work immediately when requirements are met to avoid unnecessary processing.

### Validation Checkpoints
1. After expansions, inspect `available_outputs` to confirm expected states (e.g., `account_expanded`, `period_expanded`).
2. Before publishing, ensure all required outputs (e.g., `store_totals`) are present and correctly formed.
3. Track completed steps to avoid repeating processing.

### Critical Workflow Steps
1. **Inspect Initial State**: Use `inspect` to validate starting outputs and resources before processing.
2. **Verify Prerequisites**: Ensure `dictionary_attached` and `account_index` exist before mapping; check for required outputs like `source_rows`.
3. **Process in Dependency Order**: Load dictionary → index accounts → map lines → aggregate.
4. **Expand Groups Sequentially**: Open period → account → store groups to unlock data layers.
5. **Reuse Pre-Existing Outputs**: Leverage `account_index` and `dictionary_attached` from starting_stock.
6. **Publish Promptly**: Submit worksheet immediately when deliverable outputs are ready.

*Always follow the public task/tool interface strictly for current work orders*
