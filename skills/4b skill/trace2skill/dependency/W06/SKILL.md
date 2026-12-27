---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always verify available_outputs and prerequisites using `inspect` before executing any tool.
2. Follow strict processing order: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`.
3. Review tool descriptions to confirm input requirements (e.g., `assemble_unit` requires `activate_joint`).
4. Use `inspect` to track completed operations and available resources.
5. Avoid redundant steps; only execute tools explicitly required by acceptance rules.

### Prerequisite Validation
Always use `inspect` to verify available_outputs and remaining resources match target acceptance rules before executing final processing steps. Do not assume required outputs are available; explicitly confirm their presence in the available_outputs list.

### Starting Stock Check
Review starting_stock to skip redundant steps like `form_core` when `treated_core` is available.

### Key Principles
- Reuse starting stock's activated joint output for `shape_joint` step
- Always inspect before submission to validate acceptance criteria
- Execute exactly 4 work units and 5 calls for this workflow

[See references/dependency-checking.md for detailed dependency verification steps]
[See references/packaging-requirements.md for detailed packaging steps]


## Workflow Steps

1. Use `inspect` to confirm all prerequisites are met before calling any operation.
2. Perform only operations directly required by the target's acceptance rules.
3. After each operation, call `inspect` to update available_outputs.
4. Submit when all acceptance rules are satisfied using `deliver` or `finish_work_order`.