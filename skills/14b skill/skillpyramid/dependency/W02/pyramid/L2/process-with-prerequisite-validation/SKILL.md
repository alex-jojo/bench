---
name: process-with-prerequisite-validation
description: |
  Execute a tool after validating required prerequisites to prevent irreversible workpiece failure
---

# Processing with Prerequisite Validation

## Purpose
Establish a high-level pattern for executing any tool by first validating that all required inputs are present in available_outputs, ensuring safe processing without workpiece scrapping.

## When to Use
Before executing any tool that requires specific input outputs (e.g., `form_core` needing `treat_core`, `shape_joint` needing `activate_joint`), when the workpiece has not yet been processed for those inputs.

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Tool's declared input requirements (explicit or inferred from failure analysis)
- Remaining work units (must be ≥1 for processing)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
   - Confirm all required inputs for the target tool are present in `available_outputs`
2. Execute the target tool (e.g., `treat_core`, `form_core`, `activate_joint`, etc.)
   - Consume 1 work unit and 1 call
3. Use `inspect` to verify the tool's output is available in `available_outputs`
4. Submit via `finish_work_order` or proceed to next steps if validation and execution succeed

## Verification
Confirm that the tool's required inputs are explicitly listed in `available_outputs` before execution. Use `inspect` to verify output availability post-execution.

## Constraints / Guardrails
- Cannot be used for tools with no declared inputs
- Must be executed before any tool that depends on prior processing steps
- Repeating this validation after a tool has already failed will not recover the workpiece

## Output
Confirmation that all required inputs were validated and the target tool executed safely, producing its designated output without scrapping the workpiece
