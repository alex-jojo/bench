# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Operational Sequence Guidelines
- Execute `load_dictionary` → `expand_store` → `expand_account` → `map_lines` → `index_accounts` → `aggregate` for complete workflows
- Confirm `source_rows` via `expand_store` before `map_lines` if missing
- Avoid unnecessary steps: prioritize `expand_store`, `expand_account`, `map_lines` for `store_totals`
- Use `inspect` selectively after critical steps (e.g., post-`index_accounts`) to validate progress


## Critical Workflow Checks
1. **Verify prerequisites**: Confirm `mapped_rows` exists before using expansion tools like `expand_account`.
2. **Interpret task semantics**: 'Materialize source account codes' requires `map_lines`, not direct expansion.
3. **Inspect outputs**: Use `inspect` after each step to validate available outputs match next operation requirements.

## Dependency Validation
- Always confirm required inputs exist before dependent operations (e.g., `dictionary_attached` for `index_accounts`)
- Track dependencies systematically: `index_accounts` requires `dictionary_attached` and `mapped_rows` | `aggregate` requires `mapped_rows` and `store_expanded`
- Use `inspect` after group expansions (`expand_store`, `expand_account`) to validate `source_rows` structure
- Reference [dependency mappings](references/dependency-mappings.md) for full tool requirements


## Prerequisite Verification

Before applying any tool:
1. Use `inspect` to check available_outputs
2. Confirm all prerequisites (e.g., `dictionary_attached` for `index_accounts`) are present
3. Skip operations with unmet dependencies

## Critical Path Operations

Required sequence for store_totals delivery:
1. `load_dictionary` (creates `dictionary_attached`)
2. `expand_store` (exposes `source_rows`)
3. `expand_account` (produces `account_expanded`)
4. `map_lines` (generates `mapped_rows`)
5. `index_accounts` (requires `dictionary_attached` and `mapped_rows`)
6. `aggregate` (converts `mapped_rows` → `store_totals`)
Verify completion of each step using available_outputs

## Validation Checkpoints

- After `expand_store`, inspect available_outputs to confirm `source_rows` exists.
- If `source_rows` is missing, immediately execute `expand_store` before proceeding.
- Confirm `mapped_rows` exists before calling `index_accounts`.
- Publication is only valid when all target deliverables are explicitly present in available_outputs.
- Follow dependency chain: `load_dictionary` → `expand_store` → `expand_account` → `map_lines` → `index_accounts` → `publish`

- [mapping-expansion-guide](references/mapping-expansion-guide.md)

- [workflow-execution-protocol](references/workflow-execution-protocol.md)

## File references/dependency-mappings.md

---
name: dependency-mappings
description: Required input-output dependencies for each tool
---

# Tool Dependency Mappings

## index_accounts
**Requires:**
- `dictionary_attached` (from `load_dictionary`)
- `mapped_rows` (from `map_lines`)

## aggregate
**Requires:**
- `mapped_rows` (from `map_lines`)
- `store_expanded` (from `expand_store`)

## expand_account
**Produces:**
- `account_expanded` (required for `index_accounts`)

## expand_store
**Produces:**
- `source_rows` (required for `map_lines`)

## File references/mapping-expansion-guide.md

---
name: mapping-expansion-guide
description: Best practices for mapping vs. expansion workflows
---

# Mapping vs. Expansion Workflow Guide

## Key Relationships
- `map_lines` generates `mapped_rows` (prerequisite for `index_accounts`)
- `expand_store` exposes `source_rows` (required for `map_lines`)
- `expand_account` produces `account_expanded` (required for `index_accounts`)

## Recommended Sequence
1. Expand required groups (`expand_store` → `expand_account`)
2. Map source rows (`map_lines`)
3. Index accounts (`index_accounts`)
4. Aggregate results (`aggregate`)

## File references/workflow-execution-protocol.md

---
name: workflow-execution-protocol
description: Step-by-step validation rules for workflow execution
---

# Workflow Execution Protocol

1. **Initial Inspection**: Use `inspect` to verify available outputs and identify missing prerequisites.
2. **Dictionary Attachment**: If `dictionary_attached` is missing, execute `load_dictionary` before proceeding.
3. **Group Expansion Order**: Expand groups in this sequence: `expand_store` → `expand_account` → `expand_period` to expose nested data structures.
4. **Account Indexing**: Run `index_accounts` after dictionary attachment to create mapping references.
5. **Source Rows Exposure**: Expand store groups to unlock `source_rows` output.
6. **Line Mapping**: Execute `map_lines` only after `source_rows` is available.
7. **Aggregation (if needed)**: Apply `aggregate` to produce `store_totals` if deliverable requires it.
8. **Validation Checkpoints**:
   - Confirm `mapped_rows` (and `store_totals` if used) exist in available_outputs
   - Use `inspect` to verify all prerequisites are met
   - Ensure no unprocessed groups remain open
9. **Publication**: Call `publish` only when all deliverable requirements are explicitly satisfied.

