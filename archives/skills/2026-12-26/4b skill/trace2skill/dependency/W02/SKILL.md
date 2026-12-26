# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



### Key Principles
- **Verify available resources first**: Use `inspect` to confirm pre-existing outputs before initiating new processing steps.
- **Direct tool application**: Use the specific tool that directly produces the target output when its prerequisites are met (e.g., `shape_joint` when `activate_joint` is available).
- **Post-processing inspection**: Always inspect after critical operations (e.g., `shape_joint`) to validate outputs before submission.

### Submission
Use `finish_work_order` when the product meets the target, not `deliver`. Submit only when acceptance rules are fully satisfied.



### Verification Guidelines
- Verify initial state through inspection before processing
- Execute the exact tool required for the target output when possible
- Submit immediately once all target outputs are available and acceptance criteria are met

## Workflow Patterns
[Direct Output](references/workflow-patterns.md) and [Inspection](references/workflow-patterns.md) patterns ensure efficiency and validity.



## Prerequisite Check
Before running any processing tool:
- Use `inspect` to verify all required inputs are present in available_outputs
- Confirm no missing_processing_prerequisite errors

- [Prerequisite Checks](references/prerequisite-checks.md)



## Required Workflow Sequence
1. Always inspect available_outputs before executing any processing tool
2. Follow this order: calibrate_bench → form_core → treat_core → activate_joint → shape_joint → assemble_unit → tune_unit → package_unit
3. Verify all required inputs for form_core (shaped_joint and calibrated_bench) via inspect before execution


## File references/prerequisite-checks.md

---
name: prerequisite-checks
description: Detailed guidance on input validation and workflow sequencing for processing tools
---

# Prerequisite Checks and Workflow Sequencing

## Input Validation
Before executing any processing tool:
1. Check the tool's documentation for required inputs
2. Verify all required outputs are present in available_outputs
3. If missing, wait for completion of prerequisite operations

## Workflow Sequencing
- Core processing must complete before assembly: `form_core` → `treat_core` → `shape_joint` → `assemble_unit`
- Packaging must follow assembly: `assemble_unit` → `package_unit`
- Tuning must occur after assembly: `assemble_unit` → `tune_unit`

## Monitoring Strategy
- After each operation, run `inspect` to verify outputs
- For dependent operations, wait until all required outputs are confirmed
- Use `available_outputs` to track progress and validate prerequisites

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Examples of direct output workflows and inspection patterns
---

## Direct Output Pattern
When target is a direct product of a tool (e.g., `activate_joint`), skip intermediate steps.

## Inspection Pattern
Always inspect after critical steps to confirm outputs.

## Submission Pattern
Use `finish_work_order` for local/product orders, not `deliver`.

