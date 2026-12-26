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

#### 1. Starting Stock Inspection
- Always check `starting_stock` and use `inspect` to verify available outputs. Skip redundant steps (e.g., skip `activate_joint` if output is already present).

#### 2. Dependency-Driven Processing
- Execute operations in dependency order: `treat_core → form_core → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit`. Validate inputs with `inspect` before each step.

#### 3. Single-Pass Execution
- Plan the full processing path before submission. Execute operations in one uninterrupted sequence to minimize calls and work unit usage. Use `inspect` after each step to confirm progress.

#### 4. Tool-Specific Submission
- Use the submission tool explicitly defined in the task setup: `finish_work_order` for local targets, `deliver` for product orders.

#### 5. Minimal Call Optimization
- Reuse outputs aggressively and execute only required processing steps to match the shortest call count.

### Critical Workflow Requirements
1. **Prerequisite Check**: Use `inspect` before any processing step to confirm all required inputs are available. Failures occur when tools like `form_core` are executed without verifying inputs.
2. **Sequence Enforcement**: Execute processing steps in strict order dictated by task acceptance rules. Incorrect order (e.g., shaping joints before calibration) causes irreversible failures.
3. **Dependency Validation**: Always validate outputs from previous steps match expected formats before passing to next tools.

### Validation Checkpoints
- Before each processing step, confirm all required inputs are available via `inspect`.
- Always check the task setup for submission_tool specifications.
- Count processing calls in real-time to avoid exceeding the minimum required.

### Failure Prevention
- **DO NOT** reprocess materials present in `starting_stock`.
- Always check acceptance rules before submission.
- Immediately validate outputs with `inspect` after each processing step to avoid irreversible errors.


## New Section

## Dependency Validation Checklist
- Cross-reference target acceptance rules with available outputs
- Use `inspect` to verify prerequisite availability
- Never execute processing steps not required by the target
- Document all operations in `episode_completed_operations` for traceability

## New Section

## Workflow Patterns
See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed step-ordering examples and dependency resolution strategies.

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Standard processing sequences and dependency resolution examples

## Core Workflow
1. Start with `starting_stock`
2. Execute required operations in dependency order
3. Validate outputs with `inspect`
4. Submit when all acceptance criteria are met

## Common Sequences
- `form_core → treat_core → assemble_unit → package_unit`
- `shape_joint → activate_joint → tune_unit → deliver`

## Validation Checklist
- [ ] All inputs available
- [ ] Output verified
- [ ] Acceptance rule satisfied

### Target-Specific Processing
Before executing any processing tool:
1. Check `available_outputs` contains all required inputs
2. Confirm `episode_completed_operations` includes necessary prior steps
3. Match tool outputs to target acceptance rules

### Avoiding Unnecessary Steps
- Only use tools whose outputs are explicitly required
- Do not add processing steps that create irrelevant outputs
- Always validate with `inspect` before execution

### Example:
If target requires `assemble_unit`, ensure:
- `form_core` and `shape_joint` are completed
- No unrelated steps like `treat_core` are executed
---

