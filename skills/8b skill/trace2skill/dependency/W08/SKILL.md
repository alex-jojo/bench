# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Workflow Steps
1. **Verify starting stock**: Inspect available_outputs first to avoid redundant processing.
2. **Target-aligned tool selection**: Choose tools that directly produce required outputs (e.g., `shape_joint` for joints, `form_core` for cores) to minimize steps.
3. **Critical inspections**: Validate output availability with `inspect` after key operations like `activate_joint` or `treat_core` before proceeding.
4. **Proper submission**: Use `finish_work_order` for local targets and `deliver` for product targets only after confirming all acceptance rules are satisfied.
5. **Dependency awareness**: Identify prerequisite outputs for each tool (e.g., `shape_joint` requires `starting_stock`) and arrange operations to preserve work units (e.g., calibrate before forming).


## Key Strategies

### Dependency Validation Checklist
1. Always inspect starting_stock before any processing
2. Cross-reference acceptance rules with completed outputs
3. Confirm all prerequisites are met before initiating operations
4. Validate work unit consumption during processing
5. Use `inspect` to verify completed operations before final submission

### Critical Warning
- Never use deliver for local orders.
- Avoid redundant operations or steps not explicitly required by the target's acceptance rules.
- Always inspect available_outputs before submission to confirm all required outputs match the target's acceptance rule exactly.

## Reference Patterns

- [Tool Selection Examples](references/tool-selection-patterns.md): Optimal workflows for different target types.
- [Workflow Patterns](references/workflow-patterns.md): Detailed strategies for direct output identification and validation.

## File references/tool-selection-patterns.md

## Tool Selection Patterns
### Direct Output Path
For local targets, prioritize tools that generate exact required outputs (e.g., `shape_joint` → `activate_joint` → `finish_work_order`).
### Avoid Sequential Dependencies
Skip calibration/core-forming steps if inputs are already present in starting_stock.

## File references/workflow-patterns.md

## Direct Output Workflow
1. Use `inspect` to identify the tool that directly produces the target output.
2. Execute only necessary tools in sequence.
3. Final `inspect` before submission to validate all acceptance criteria.

## Critical Checkpoints
- Always verify starting_stock availability first.
- Avoid processing chains that consume resources prematurely.
- Confirm all required outputs exist before final submission.

