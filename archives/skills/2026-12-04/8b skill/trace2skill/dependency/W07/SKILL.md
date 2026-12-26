# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Workflow Principles
1. **Prerequisite Validation**: Use `inspect` to verify all required inputs (e.g., `calibrate_bench` for `form_core`) are available. Cross-check tool requirements against the target’s acceptance rule and starting_stock.
2. **Dependency Sequencing**: Complete operations in dependency order (e.g., `shape_joint` → `activate_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`).
3. **Inspection Protocol**: Inspect after every 2 steps and before critical operations like `tune_unit`. Critical steps require explicit input verification.
4. **Redundancy Avoidance**: Skip steps producing outputs not in the target’s acceptance rule. If an output isn’t required by any subsequent tool or deliverable, omit it.

### Critical Workflow Steps
1. **Direct Tool Identification**: Prioritize tools that directly produce target outputs (e.g., `assemble_unit` for assembly-station output).
2. **Starting Stock Inspection**: Verify `starting_stock` and `available_outputs` to avoid redundant processing.
3. **Submission Strategy**: Use `finish_work_order` for local targets and `deliver` for product/delivery orders.

### Verification Checklist
1. Always call `inspect` before submission to confirm required outputs are present
2. Match tool requirements exactly with the target’s acceptance rule
3. Validate dependencies using `inspect` output counts
4. Use `deliver` only when all product acceptance rules are satisfied
5. Confirm submission tool aligns with task type before finalizing


## Critical Path Identification

1. Cross-reference target outputs with tool outputs
2. Prioritize tools with direct matches
3. Avoid unnecessary processing steps
- Follow sequential dependencies (e.g., `form_core` → `treat_core` → `assemble_unit` → `calibrate_bench`)
- Use `inspect` to verify dependencies after each operation

## Output Verification

1. Inspect after each production step
2. Confirm required outputs are present
3. Only submit when all acceptance criteria are met
- Validate output counts against acceptance rules
- Ensure no missing prerequisites for dependent operations

- [Dependency verification patterns](references/workflow-patterns.md)

## File references/workflow-patterns.md

## Dependency Verification Patterns
- Before `tune_unit`: Ensure `form_core` and `treat_core` are completed via `inspect`
- Submission validation: Count outputs against acceptance rules using `inspect` output
- Critical path: Always validate prerequisites for tools with hidden dependencies

