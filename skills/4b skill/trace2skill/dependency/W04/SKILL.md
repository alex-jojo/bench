# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always verify tool prerequisites using `inspect` before execution. Check available_outputs and episode_completed_operations for required inputs.
2. Follow strict dependency order: treat_core → form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. Verify each output exists before proceeding.
3. Use `inspect` after critical operations to confirm state and infer completed steps.
4. Avoid redundant operations not explicitly required by acceptance rules.
5. Track work_units and remaining_calls to optimize step selection.
6. Refer to [workflow-patterns.md](references/workflow-patterns.md) for detailed sequences and checks.

### Required Pre-checks
Before executing any tool, use `inspect` to verify all required inputs are available and meet acceptance rules. This prevents premature execution with missing dependencies.

### Operation Sequence
Follow this order: treat_core → form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. Packaging must only occur after assembly and treatment steps are completed.

### Inspection Protocol
Use `inspect` regularly to validate available_outputs and remaining resources. This helps identify missing prerequisites and avoids irreversible failures from incorrect tool calls.

### Submission Checklist
- Verify output:treat_core exists
- Verify output:form_core exists
- Verify output:activate_joint exists
- Verify output:shape_joint exists
- Verify output:assemble_unit exists
- Use `finish_work_order` for final submission

### Direct Submission Guidelines
Follow this sequence when output meets acceptance criteria: 1. Perform required operation (e.g., treat_core) 2. Inspect output 3. Submit via finish_work_order
DO NOT: Add unnecessary operations when output already meets target requirements

### Inspection Protocol
- Inspect after each processing step to confirm available_outputs match target requirements
- Always verify starting stock (form_core/treat_core) before processing
- Use `inspect` to confirm all required outputs are present before submission


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Examples of correct tool sequences and checks

# Core Workflow Pattern
1. Calibrate bench
2. Inspect to confirm calibration
3. Form core only after all prerequisites are met

# Redundancy Avoidance
- Do not tune unit if not required by acceptance rules
- Skip unnecessary packaging if target does not require it

# Inspection Best Practices
- Run inspect after calibration
- Run inspect before form_core
- Use inspection results to infer completed operations

