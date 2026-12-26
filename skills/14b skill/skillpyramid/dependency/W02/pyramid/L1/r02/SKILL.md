---
name: dependency-w02-r02
description: |
  Form Core Output Production with Prerequisite Validation
---

# Form Core Output Production

## Purpose
Produce `output:form_core` using the `form_core` tool after validating required prerequisites through reuse delegation.

## When to Use
When the target is to produce `output:form_core` and the starting stock contains `output:treat_core` (validated via prerequisite check).

## Inputs / Expected Context
- `output:treat_core` in starting_stock (validated via [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation])
- Remaining work units ≥1 for processing

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation] to confirm `output:treat_core` is available
2. Execute `form_core` tool to produce `output:form_core` (consumes 1 work unit and 1 call)
3. Use `inspect` to verify `output:form_core` availability
4. Submit via `finish_work_order` if validation and production succeed

## Verification
Confirm `output:form_core` appears in available_outputs after step 2, and prerequisite validation completes without error.

## Constraints / Guardrails
- Requires `output:treat_core` in starting_stock (validated by reused skill)
- Repeating `form_core` after success would scrap the workpiece
- Prerequisite validation must occur before tool execution

## Output
`output:form_core` produced successfully with validated dependencies
