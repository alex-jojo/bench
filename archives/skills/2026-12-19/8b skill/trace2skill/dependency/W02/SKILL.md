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

## Critical Validation Workflow
1. **Inspect Starting Stock**: Always check `available_outputs` first to use pre-existing materials and avoid redundant processing.
2. **Direct Processing**: Use the tool that directly produces the required output when available, minimizing unnecessary steps.
3. **Verify Completion**: Inspect after processing to confirm outputs are successfully created before submission.
4. **Resource Check**: Always verify remaining resources and prerequisites before attempting new processing steps.

✗ [Submission Guidelines](references/submission-guidelines.md)
✗ [Workflow Patterns](references/workflow-patterns.md)
## Critical Workflow Steps
1. **Verify Dependencies**: Confirm all required inputs are available in `available_outputs` via inspect before executing any processing tool.
2. **Track Tool Requirements**: Explicitly note each tool's input requirements from its `produces` and acceptance rules.
3. **Check Prerequisites**: For critical operations like `assemble_unit`, ensure all prerequisite outputs (e.g., `form_core`, `shape_joint`) are completed.
4. **Validate Outputs**: After each operation, inspect to confirm expected outputs match tool specifications.
5. **Complete Workflow**: Execute all required processing steps in inferred sequence before submission.

## Common Pitfalls
- Do not assume dependencies - use inspect to confirm implicit requirements
- Never submit before completing all target-specific processing steps
- Avoid redundant operations consuming work units
- Do not execute tools without verifying their input requirements

### Direct Output Identification
Always check if any tool directly produces the target output without intermediate steps. For example, the `treat_core` tool directly generated the required output in successful runs.

### Core Formation Priority
Prioritize forming the core early to establish a stable foundation for subsequent operations. Process joints and calibration sequentially to maintain workflow continuity.

### State Verification
Inspect available_outputs after critical processing steps (form_core, treat_core, assemble_unit) to confirm required outputs exist before submission. This prevents submission failures and ensures workflow continuity.

### Submission Tool Selection
Use `finish_work_order` for local targets requiring specific outputs and `deliver` for product/delivery orders needing full acceptance checks. Verify the work order type in the task instructions before finalizing.


## File references/submission-guidelines.md

## Submission Tool Mapping
- Use 'deliver' for product deliverables (requires all acceptance rule outputs)
- Use 'finish_work_order' for local orders
- Never use 'finish_work_order' for product targets

## File references/workflow-patterns.md

## Workflow Patterns

### Dependency Verification
1. Always check available_outputs before processing
2. Cross-reference tool requirements with target acceptance rules
3. Use inspect to confirm prerequisites

### Minimal Processing
Only execute steps required by the target's acceptance rules. Common unnecessary steps include:
- Unrelated joint activation/shaping
- Extra calibration when not required
- Non-target-specific assembly operations

