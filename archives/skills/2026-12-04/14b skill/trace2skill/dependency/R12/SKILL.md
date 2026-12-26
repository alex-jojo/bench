# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Identify and prioritize the required output for the current task, then apply only the necessary processing steps to achieve it. Always verify prerequisites (e.g., account_index before load_dictionary) and use inspect to confirm available outputs. Focus on the explicitly requested deliverable before addressing other potential needs.


## Prerequisite Verification
Before executing any tool, use `inspect` to confirm required inputs (e.g., `account_index`, `source_rows`) are present in available_outputs. Never assume dependencies are automatically satisfied.


## Critical Workflow Rules
1. **Operation Sequencing**: Expand period (expand_period) → index accounts (index_accounts) → expand store (expand_store) → map lines (map_lines) → aggregate (aggregate) → publish.
2. **Resource Management**: Monitor work_units and avoid irreversible operations when remaining_calls < 3.
3. **Output Prioritization**: Address core deliverables (e.g., `dictionary_attached`, `mapped_rows`) before ancillary operations.


## Best Practices
- Use `load_dictionary` first to attach reference data.
- Expand groups (store, period) only when required by the deliverable.
- Reuse existing outputs (e.g., `account_index`) to avoid redundant processing.
- Publish immediately when required outputs are explicitly satisfied.


## References
For detailed patterns, see:
- [Dependency Management](references/dependency-management.md)
- [Prerequisite Checklist](references/prerequisite-checklist.md)
- [Workflow Patterns](references/workflow-patterns.md)


## Tool-to-Deliverable Mapping
- `dictionary_attached` → load_dictionary
- `mapped_rows` → map_lines
- `store_totals` → aggregate
Always associate deliverables with their sole production tools to avoid workflow dead-ends.


## File references/dependency-management.md

---
name: dependency-management
description: Best practices for managing tool dependencies and operation ordering
---

# Dependency Management Patterns

## Prerequisite Check Workflow
1. Use `inspect` to read available_outputs
2. For each tool, verify all required inputs are present
3. Execute prerequisite tools (e.g., index_accounts before load_dictionary)

## Operation Ordering Rules
- Always complete core deliverable requirements first
- Expand groups (expand_store, expand_period) only when required by the deliverable
- Use the task description to identify which outputs are critical for publication

## Example: Dictionary Attachment Task
1. Check if account_index exists via inspect
2. If missing, execute index_accounts
3. Then execute load_dictionary
4. Only then perform expansions if needed

## File references/prerequisite-checklist.md

---
name: prerequisite-checklist
description: Validation patterns for operation dependencies
---

# Prerequisite Validation Checklist

## Before map_lines
1. Confirm `account_index` exists (from index_accounts)
2. Verify `store_expanded` is available (from expand_store)
3. Ensure `source_rows` is in starting_stock
4. Check that no prior operation has voided the candidate

## Before aggregate
1. Validate `mapped_rows` exists (from map_lines)
2. Confirm grouping keys are defined in the task parameters
3. Ensure no unmet dependencies in available_outputs

## Resource Check
Always verify remaining_calls ≥ 3 before applying irreversible operations.

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed examples of successful processing sequences and validation steps
---

# Workflow Pattern Examples

## Pattern 1: Dictionary Attachment First
**When**: Before any mapping operation
**Action**: Use `load_dictionary` to attach account dictionaries
**Why**: Ensures accurate account-to-line mapping in `map_lines`

## Pattern 2: Output-Driven Operation Sequencing
**Example sequence**:
1. `load_dictionary` → produces `dictionary_attached`
2. `map_lines` → produces `mapped_rows`
3. `aggregate` → produces `store_totals`
**Why**: Directly creates the deliverable output with minimal steps

## Pattern 3: Pre-Publication Validation
**Check**: Use `inspect` to verify `store_totals` exists in available_outputs
**Command**: `publish` only when deliverable requirements are fully met

