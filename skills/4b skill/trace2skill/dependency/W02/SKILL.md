---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always inspect available_outputs before executing any processing step
2. Verify all required inputs for each tool using its documented prerequisites
3. For interdependent steps (e.g. form_core), ensure activated_joint, shaped_joint, and calibrated_bench are available
4. Do not execute steps that require multiple prerequisites without confirming their availability

### Prerequisite Verification
Before running any processing tool, use the `inspect` tool to confirm all required inputs are available. This prevents errors from missing prerequisites.

### Dependency Order
Process tools in an order that respects their dependencies. For example, `activate_joint` must be completed before `shape_joint` can be executed.

### Critical Step Enforcement
Do not skip steps that are essential for subsequent operations. Every tool has specific prerequisites that must be met before execution.

### Processing Steps
1. Check all prerequisites are available before starting any processing step.
2. Process in the order specified by the task rules (e.g., form_core before assemble_unit).
3. After each processing step, inspect to confirm outputs are generated.
4. Validate all required outputs are completed before submission.

Refer to references/prerequisite-checking-patterns.md for detailed workflows on validating dependencies and using inspection effectively.
