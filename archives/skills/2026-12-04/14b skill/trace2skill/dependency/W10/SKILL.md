---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer dependencies from work-order histories and execute the minimal processing sequence required to achieve the target. Prioritize backward chaining from the final output, reuse pre-existing resources, and execute each required step exactly once in optimal order.


## Dependency Sequencing Workflow
Follow this logical order to ensure prerequisites are available for later operations:
- `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`

**Validation Steps**: 
- Use `inspect` after each major processing step (e.g., `assemble_unit`, `tune_unit`) to verify alignment with acceptance rules.
- Never assume delivery readiness - check output requirements through inspection before using `deliver`.
- Execute each required operation exactly once. Avoid retries or corrections that increase call counts.


## Submission Validation & Verification

- [ ] Use `inspect` to confirm target output exists in `available_outputs`
- [ ] Verify all acceptance rules are satisfied via inspection
- [ ] Use `finish_work_order` for local targets requiring named outputs
- [ ] Use `deliver` only for full product deliveries with complete acceptance rules
- [ ] Never assume outputs exist; validate before submission

**Pre-Submission Checklist**: 
- Confirm all required outputs (e.g., `form_core`, `assemble_unit`, `tune_unit`) are available in `available_outputs`.
- Ensure `new_required_outputs_total` is zero.
- Cross-reference available_outputs against the target's acceptance rules.
- Perform inspection after 3+ operations to identify missing dependencies.


## Target-Driven Workflow & Output Targeting
1. **Backward planning**: Identify the final required output (e.g., `output:tune_unit`) and work backward through dependencies to determine required intermediate steps.
2. **Direct output targeting**: If the target output is explicitly named (e.g., `output:activate_joint`) or pre-existing in starting_stock, execute the corresponding tool directly (e.g., `activate_joint`). Skip intermediate steps that do not contribute to the final target.
3. **Explicit output generation**: Generate all required outputs explicitly, even if some are preloaded, to satisfy task dependencies (e.g., produce `form_core` even if `treat_core` exists).


## Prerequisite Verification & Resource Optimization
1. **Inspect before critical steps**: Use `inspect` to confirm required inputs for target tools (e.g., `tune_unit`, `package_unit`) are present in `available_outputs`.
2. **Validate dependencies**: Before executing any processing tool, verify all inputs are available via `inspect` to avoid irreversible failures.
3. **Target-focused workflow**: Analyze starting_stock and target output to identify minimal required operations. Skip steps not directly contributing to the final deliverable (e.g., bypass `form_core` if `output:treat_core` is already present).
4. **Leverage starting stock**: Check `starting_stock` for pre-existing outputs (e.g., `output:treat_core`) before initiating new processing. Reuse these to minimize resource consumption and avoid redundant steps.
5. **Avoid unnecessary steps**: Skip operations that do not directly contribute to the target output (e.g., `shape_joint` was irrelevant for `output:form_core`).
