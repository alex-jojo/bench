# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing rules from work-order histories while adhering to the public task/tool interface. Prioritize verification, efficiency, and error prevention based on observed success patterns. Reuse supplied outputs strategically and follow output dependency chains to avoid redundant operations.


- **Reuse Supplied Outputs Strategically**: Prioritize using pre-existing outputs like `dictionary_attached`, `period_expanded`, and `store_expanded` from starting_stock to avoid redundant processing and conserve work units.


## Initial Inspection
Use the `inspect` tool first to identify missing outputs and available resources. This informs the necessary steps and avoids redundant operations.

## Prerequisite Setup
Load external references (e.g., dictionaries) using `load_dictionary` before initiating data transformation steps like `map_lines`. This ensures dependencies are resolved before processing.

## Index Accounts Before Mapping
Always execute `index_accounts` before `map_lines` to establish account-to-reporting-line mappings. This ensures source rows can be accurately transformed.


## Expansion Order Strategy

When expanding nested groups, follow this sequence: 1. Expand store groups first using `expand_store`, 2. Then expand period groups with `expand_period`, 3. Finally expand account groups via `expand_account`. This order ensures required outputs are revealed without redundant operations.

## Output Reuse Protocol

Before performing any processing, inspect available_outputs. If required outputs like `account_index` or `dictionary_attached` are already present, skip their recreation. This reduces work unit consumption and avoids processing conflicts.

## Critical Processing Workflow

1. Always complete **index_accounts** before using **map_lines** to ensure account mappings are established.
2. Execute **aggregate** after **map_lines** to generate required **store_totals** output.
3. Verify all prerequisites (e.g., account_index, mapped_rows) are present before applying dependent operations.
4. Confirm worksheet readiness by checking for required outputs (store_totals) before publishing.

## Validation Checkpoints

1. After expansion, verify the produced output matches the expected type (e.g., `store_expanded`).
2. Confirm reused outputs are valid by checking their metadata.
3. Before publishing, ensure all dependencies in the processing graph are satisfied.
4. Validate store_totals existence before final publication.
5. Use `inspect` to confirm available outputs before critical steps.

## Best Practices

- **Verify Required Outputs Before Submission**: Use `inspect` to confirm deliverables meet requirements before finalizing with `publish`.
- **Directly Target Missing Outputs**: Identify the single tool required to produce the target output (e.g., use `index_accounts` for `account_index`) without unnecessary intermediate steps.
- **Leverage Inspection for State Verification**: After critical operations, use `inspect` to validate worksheet state and catch errors early.
- **Avoid Redundant Operations**: Skip expansions unless explicitly required by the deliverable. Only apply: `map_lines` if source_rows needs transformation, `aggregate` if store grouping is explicitly requested.


- **Immediate Publication**: Submit the worksheet as soon as deliverables are complete to prevent unnecessary steps.


- **Follow Output Dependency Chains**: Process data in required sequence: `index_accounts` → `expand_account` → `map_lines` → `publish`. Verify prerequisites (e.g., `source_rows`) are available before executing downstream operations.


- **Confirm Group Expansion Order**: Ensure expansion follows store → period → account to unlock nested dependencies.


- **Process Prioritization**: Prioritize operations that directly produce required deliverables. Focus on completing explicitly required outputs like `mapped_rows`.


- **Publishing Strategy**: After each processing step, check available_outputs for the target deliverable. If the required output (e.g., `store_totals`) is present, immediately execute `publish`. This prevents unnecessary processing and optimizes resource use.


- **Failure Prevention**: Do not apply `map_lines` without first completing `index_accounts`. Do not skip `aggregate` even if `mapped_rows` exists.


- **References**: [Output Validation Checklist](references/output-validation.md): Detailed steps to confirm worksheet readiness for publication.

## File references/output-validation.md

---
name: output-validation-checklist
description: Steps to validate worksheet outputs before publication
---

# Output Validation Checklist

1. **Check required outputs**: Confirm all outputs named in the task target exist in available_outputs
2. **Verify processing completeness**: Ensure no pending expansions or mappings are needed
3. **Inspect resource status**: Use the 'inspect' tool to confirm work units remain available
4. **Validate data integrity**: Cross-check mapped_rows and store_totals against source data
5. **Confirm no missing prerequisites**: Ensure all tool operations with dependencies have been completed

