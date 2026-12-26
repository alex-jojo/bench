# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Data Preparation Requirements

- `index_accounts` requires expanded account data (`account_expanded`).
- `map_lines` depends on:
  * Expanded store groups (`store_expanded`) providing `source_rows`
  * Completed `account_index`
- `aggregate` requires `mapped_rows` as input.


## Workflow Execution Principles

1. **Reuse Available Outputs**: Always check existing outputs (e.g., `dictionary_attached`, `account_index`) before performing new operations to avoid redundancy.

2. **Strict Processing Order**: Follow this sequence: `expand_period` → `expand_account` → `expand_store` → `load_dictionary` → `index_accounts` → `map_lines` → `aggregate` → `publish`. Verify prerequisites with `inspect` before each step.

3. **Direct Output Prioritization**: Identify and execute the single tool that directly produces the required output (e.g., `load_dictionary` for `dictionary_attached`). Skip irrelevant operations.

4. **Minimal Call Strategy**: Complete only steps directly required for the deliverable. Avoid exploratory actions.

5. **Immediate Publication**: Submit the worksheet as soon as the target output (`mapped_rows` or `store_totals`) is achieved.


For detailed dependency validation examples and deliverable alignment rules, see [processing-guidelines.md](references/processing-guidelines.md).


## Failure Prevention Checklist

- [ ] Confirm `store_expanded` is present in available_outputs before invoking `publish`
- [ ] Avoid expanding non-critical groups (e.g., account/period) if they block essential operations
- [ ] Use `inspect` to validate remaining work units align with critical steps
- [ ] Ensure `mapped_rows` is available before `aggregate` execution


## Resource Management & Efficiency

- **Limit Inspection Calls**: Use `inspect` only once before critical operations (e.g., before `index_accounts`) and avoid routine use to conserve work units.
- **Count Tool Calls**: Aim for minimal execution (target: 4 calls for this task) by reusing completed outputs and avoiding redundant operations.
- **Validate Available Outputs**: After each operation, confirm required intermediates (e.g., `source_rows`, `account_index`) are present via `inspect`.
- **Publish Immediately**: Submit the worksheet as soon as target outputs (`mapped_rows` or `store_totals`) are confirmed in available_outputs.


## Verification Checkpoints

- Confirm group expansions (`period_expanded`, `account_expanded`, `store_expanded`) complete before indexing.
- Validate `account_index` exists before mapping lines.
- Ensure `mapped_rows` matches deliverable requirements before publishing.
- Use `inspect` at each stage to confirm prerequisites are met.


## File references/processing-guidelines.md

# Processing Guidelines

### Dependency Validation Examples
- `expand_period` → `expand_account` → `expand_store` → `load_dictionary` → `index_accounts` → `map_lines` → `aggregate` → `publish`
- Always validate `inspect` output before proceeding with dependent operations

### Deliverable Alignment
- For `mapped_rows` deliverables: skip `aggregate` unless explicitly required
- For `store_totals`: ensure `expand_store` is completed before `aggregate`

### Failure Prevention
- Confirm `store_expanded` is available before `publish`
- Use `inspect` to verify source_rows integrity after each operation
- Prioritize operations directly tied to deliverable requirements

