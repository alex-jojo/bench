# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Critical Workflow Protocol
1. **Dependency Verification**: Use `inspect` to confirm all required inputs are in `available_outputs` or starting_stock. Follow the sequence: `form_core` → `treat_core` → `shape_joint` → `activate_joint` → `assemble_unit`. Avoid non-essential tools like `calibrate_bench` or `tune_unit` unless required by the target.
2. **Strict Dependency Order**: Prioritize core-first creation (e.g., `form_core`, `treat_core`) to establish foundational inputs. Validate starting_stock first to avoid redundant processing.
3. **Minimal Processing**: Execute only operations needed to fulfill the target's acceptance rule. Use `inspect` to validate available_outputs match requirements before proceeding.
4. **Submission Protocol**: Use `finish_work_order` for submissions. Verify all outputs in the target's acceptance rule are completed before final submission.

## Key Strategies
- Always perform an initial inspection to identify pre-existing outputs and avoid redundant steps.
- Directly apply tools that produce the target output (e.g., `activate_joint` for joint outputs).
- Use `inspect` after each processing step to confirm output availability.
- Package units before submission (execute `package_unit`).

⚠️ **Failure Prevention**: Missing prerequisites (e.g., `treat_core` for `form_core`) cause irreversible failures. Always inspect `available_outputs` before tool execution. If a tool fails, immediately check for missing inputs and revalidate dependency chains.


## Critical Path Guidance

Focus on sequential operations that directly contribute to the target output. For example, if `assemble_unit` requires `form_core`, execute these in sequence without diversion. Use `inspect` after each step to validate progress before proceeding. Verify all prerequisites from starting_stock and target requirements before processing. Prioritize operations on the direct path to the target output, avoiding unnecessary steps. Submit immediately upon completing the required deliverable using `finish_work_order` or `deliver`.

- [acceptance_criteria](references/acceptance_criteria.md)

## File references/acceptance_criteria.md

---
title: Acceptance Criteria Verification
---
Always cross-reference available_outputs with the target's acceptance rule. For product-orion, ensure `tune_unit` and `package_unit` are completed before submission. Use `inspect` to confirm all required outputs exist in `available_outputs`.

