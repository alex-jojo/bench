# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## New Section

## Critical Workflow Checks
- Always inspect available_outputs before executing operations
- Confirm required outputs (e.g., source_rows) exist before expansions
- Avoid operations producing already-existing outputs
- Recover from failures by checking if subsequent steps (e.g., aggregation) can still complete deliverables
- Do not terminate prematurely after failed operations
## Key Workflow Principles
- **Verify prerequisites**: Check initial state for required inputs (`account_index`, `dictionary_attached`) before transformative operations. Use `inspect` to confirm available_outputs and avoid missing prerequisites.
- **Direct path to deliverables**: Prioritize generating exactly the requested output (`mapped_rows`, `store_totals`) through minimal, necessary processing. Reuse supplied outputs like `starting_stock` to avoid redundant operations.
- **Expand outermost groups first**: Unlock nested data layers by expanding `store`, `period`, or `account` groups sequentially before mapping or aggregating.

## Critical Steps
1. **Load dictionary first**: Use `load_dictionary` before mapping to ensure accurate account-to-line translation.
2. **Map before aggregating**: Create `mapped_rows` via `map_lines` before using `aggregate` to produce `store_totals`.
3. **Validate after expansion**: Inspect output availability after each group expansion to confirm progress toward deliverables.

## Common Pitfalls
- **Do not expand nested groups**: Always open outermost groups first to establish data access prerequisites.
- **Never map without a loaded dictionary**: This causes incorrect line assignments and processing failures.
- **Avoid out-of-order processing**: Check output dependencies (e.g., `source_rows`, `dictionary_attached`) before applying tools.

## Publishing Protocol
Publish immediately when all required outputs are available. This minimizes unnecessary processing steps and optimizes call efficiency.

- [Required output dependency pattern](references/workflow-patterns.md)


## File references/workflow-patterns.md

# Required Output Dependency Pattern
1. Always inspect initial state
2. Expand account > period > store groups
3. Confirm all outputs in task target are generated
4. Publish only when worksheet meets deliverable criteria

