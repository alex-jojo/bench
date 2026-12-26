# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

See [Workflow Patterns](references/workflow-patterns.md) for standard processing sequences and dependency validation examples.

## Reference: Dependency Patterns
See [Dependency Patterns](references/dependency-patterns.md) for detailed examples of required input-output relationships between tools.

## Validation Checkpoints
- After each processing step, use `inspect` to confirm success and output availability.
- If a step fails, stop and re-examine prerequisites rather than repeating the operation.
- For delivery, cross-reference available_outputs with target acceptance rules before using `deliver`.

## Direct Processing Checklist
1. Inspect starting_stock and target output requirements
2. Verify if target output has no prerequisites (e.g., output:treat_core in this case)
3. Execute the single required operation directly
4. Confirm output availability via inspection before submission

See [Direct Processing Examples](references/direct-processing.md) for examples of output dependencies and when direct processing applies.

## Output Reuse Strategy
When processing steps are optional (e.g., 'output:treat_core' exists in starting_stock), skip them to conserve work units. Always prioritize reusing completed outputs from starting_stock or previous operations.

## Submission Verification Rule
Only use finish_work_order after inspection confirms all required outputs are present in available_outputs. Premature submission is a common failure mode.

## Inspection First Rule
Always use the inspect tool first to verify starting_stock and available_outputs. This determines which processing steps can be skipped or require execution.

## Critical Workflow Rules

1. **Verify Prerequisites First**: Before executing any tool, use `inspect` to confirm all required inputs are present in available_outputs. Example: `shape_joint` requires `output:activate_joint`.

2. **Analyze Target Dependencies**: Map the target output's required inputs backward through the toolchain. For `output:shape_joint`, this means ensuring `output:activate_joint` is produced before attempting shaping.

3. **Avoid Redundant Processing**: Cross-reference each step with the target's acceptance rules. If `output:form_core` is not part of the target's dependencies, skip it entirely.

4. **Diagnose Failures with Inspection**: When a tool fails, immediately run `inspect` to identify missing prerequisites or conflicting operations.

5. **Core-Forming Priority**: For assembly tasks, `treat_core` must be executed before `form_core` as it is a mandatory prerequisite.

6. **Target-Specific Execution**: Only perform processing steps that directly contribute to the target output. If the target can be produced directly from starting_stock, execute it immediately without intermediate steps.

## Dependency Verification Protocol
1. Begin every work order by calling `inspect` to read available_outputs and episode_completed_operations
2. Use inspection results to determine if target outputs can be produced directly from starting_stock
3. Map dependencies systematically: create a graph of required outputs for each tool (e.g., `treat_core` → `form_core`)
4. Confirm all required inputs for a processing step are present and valid before execution
5. Skip operations that produce outputs already present in starting_stock unless explicitly required by the target
6. Focus only on steps directly required for the target output to avoid unnecessary operations


## Submission Protocol

### Submission Protocol
- Verify all required outputs are present using the 'inspect' tool before calling 'finish_work_order'.
- Do not submit until the workpiece meets the target acceptance rules explicitly stated in the task description.
- Follow strict prerequisite sequences for assembly: `output:treat_core` → `output:form_core` → `output:shape_joint` → `output:assemble_unit`.
- Use `finish_work_order` for product-vela targets or `deliver` for delivery orders only after confirming all required outputs are present via `inspect`.

## File references/dependency-patterns.md

---
name: dependency-patterns
description: Examples of required input-output relationships between tools
---

# Dependency Patterns for Workflow Steps

## Core Processing Chain
1. `shape_joint` → `activate_joint` (optional, depends on target)
2. `treat_core` → `form_core` (required: treated core input for core-forming)
3. `assemble_unit` → `tune_unit` → `package_unit` (sequential for unit completion)

## Acceptance Rules
- `deliver` requires all outputs in the product order's acceptance rule
- `finish_work_order` requires the target output specified in the task

## Common Mistakes
- Skipping `treat_core` before `form_core` (missing prerequisite)
- Assuming `calibrate_bench` is required for all targets (not always necessary)
- Overlooking that `inspect` must be used before critical steps to verify available outputs

## File references/direct-processing.md

# Direct Processing Examples
This guide provides examples of when direct processing applies (e.g., output:treat_core with no prerequisites) and how to identify such cases.

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Common processing sequences for manufacturing tasks
---

# Manufacturing Workflow Patterns

## Standard Assembly Sequence
1. `assemble_unit` (output:assemble_unit)
2. `tune_unit` (output:tune_unit)
3. `package_unit` (output:package_unit)

## Prerequisite Validation
Before `package_unit`, ensure:
- `output:tune_unit` exists in available_outputs
- All intermediate steps are completed
- Resource constraints allow full execution

## Error Prevention Checklist
- [ ] Use `inspect` before final steps
- [ ] Follow documented sequences
- [ ] Verify output dependencies

