# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Workflow Validation
1. Use `inspect` before executing any tool to verify available_outputs and prerequisite fulfillment
2. Cross-reference task description with available outputs to ensure required inputs exist
3. Document all operations in `episode_completed_operations` for traceability

### Critical Dependency Checks
- Always verify prerequisites like `calibrate_bench` before core-forming steps
- Confirm `shape_joint` requires `activate_joint` output
- Avoid irrelevant steps (e.g., `shape_joint` for assembly-station targets)

### Resource Management
- Only execute steps directly contributing to the target deliverable
- Track remaining work units to avoid exhaustion
- Use `inspect` to validate against acceptance rules at each stage


## New Section

## Key Workflow Patterns
1. **Validation First**: Confirm required outputs exist via `inspect` before submission
2. **Dependency Order**: Process operations in sequence that satisfies prerequisite requirements
3. **Submission Strategy**: Use `finish_work_order` for local targets, `deliver` for product orders
4. **Resource Optimization**: Leverage starting_stock first, then chain operations using prior outputs
5. **Single Submission**: Only submit when all acceptance rule outputs are complete

See [Workflow Patterns](references/workflow-patterns.md) for validated sequences and failure prevention strategies.
## Workflow Execution Guidelines

1. **Prerequisite Verification**: Before using any tool, confirm all required inputs are in available_outputs. Use `inspect` to validate dependencies and avoid 'missing_processing_prerequisite' errors.
2. **Minimal Step Prioritization**: Execute only processing steps explicitly required by the target's acceptance rules. Avoid non-essential operations like `calibrate_bench` or `activate_joint` unless mandated by dependencies.
3. **Resource Management**: Track work units and calls to prevent depletion from unnecessary steps. Prioritize operations directly contributing to the final deliverable.
4. **Acceptance Rule Compliance**: Cross-check available_outputs against the target's acceptance rules before submission. Ensure all required outputs (e.g., `package_unit`, `tune_unit`) are completed in the correct order.
5. **Submission Validation**: Use `finish_work_order` for local orders (single output) and `deliver` for product orders (multiple outputs). Always inspect available_outputs after each step to prevent premature submission.
6. **Continuous Inspection**: Run `inspect` after every operation to validate progress against the target's dependency chain and identify missing prerequisites.

### Direct Tool Utilization
Use the exact tool required for the target output (e.g., `form_core` for formed core) to minimize steps and avoid unnecessary processing.

### Inspection Checkpoints
Perform inspection after critical operations like treatment, assembly, or joint activation to validate intermediate results and ensure alignment with acceptance rules.

### Submission Strategy
Use `finish_work_order` for local targets (e.g., treated core) and `deliver` for product orders. Match submission tools to task types to avoid rejection.

### Key Practices
- **Verify starting_stock first** to avoid redundant processing
- **Execute only required operations** for target outputs
- **Submit immediately** using the appropriate tool

### Mandatory Workflow
Follow sequence: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`. Confirm outputs via `inspect` before dependent operations.

### Acceptance Rules
Local orders require named outputs; product orders require full acceptance rules. Never add unnecessary processing steps. Validate all dependencies before final operations.


## File references/workflow-patterns.md

# Workflow Patterns

## Validated Sequences
- Core Formation Path: `treat_core` → `form_core` → `assemble_unit`
- Joint Activation Path: `calibrate_bench` → `activate_joint` → `shape_joint` → `assemble_unit`
- Packaging Path: `assemble_unit` → `tune_unit` → `package_unit`

## Common Failure Patterns
- Missing `calibrate_bench` before core-forming steps
- Attempting `shape_joint` without `activate_joint`
- Submitting before all acceptance rule outputs are complete

## Best Practices
- Always inspect after critical operations
- Prioritize required outputs from starting_stock
- Validate dependencies before processing

