# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always verify required inputs for each processing tool using `inspect` before execution
2. Use `inspect` to confirm available outputs and completed operations
3. Follow the sequence: calibrate_bench → form_core → treat_core → shape_joint → assemble_unit → tune_unit → package_unit → deliver
4. Avoid executing form_core until all prerequisites are confirmed

### Dependency Validation
- Verify form_core is available before calling assemble_unit
- Check tool dependencies in task rules before execution
- Validate all required inputs for target operations (e.g., assemble_unit requires form_core) before submission

### Strategic Inspection
- Run `inspect` after critical steps (e.g., assembling, treating, forming) to confirm state
- Check acceptance rules to ensure all target requirements are met before submission

- [workflow-patterns](references/workflow-patterns.md)


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed processing order and prerequisite check patterns
---

# Processing Order Patterns
- Always complete `tune_unit` before `package_unit`
- `form_core` must precede `treat_core`
- `activate_joint` requires `shape_joint` as a prerequisite
- `assemble_unit` must follow `shape_joint`

# Prerequisite Check Patterns
1. Use `inspect` to verify all required outputs exist
2. Check acceptance rules for required outputs
3. Validate input dependencies for each tool call

# Example
```python
# Correct order
inspect()
calibrate_bench()
form_core()
treat_core()
shape_joint()
assemble_unit()
tune_unit()
package_unit()
```

# Note: Always use `inspect()` before executing any processing step to confirm available outputs.

