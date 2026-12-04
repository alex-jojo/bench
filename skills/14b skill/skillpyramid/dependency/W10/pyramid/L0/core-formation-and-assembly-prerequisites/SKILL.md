---
name: core-formation-and-assembly-prerequisites
description: |
  Generate foundational core and assembly outputs required for product workflows
---

# Core Formation and Assembly Prerequisites

## Purpose
Provide the essential `output:form_core` and `output:assemble_unit` outputs needed as prerequisites for product assembly, delivery, and other dependent workflows.

## When to Use
When any product or delivery workflow requires `output:form_core` and `output:assemble_unit` as foundational steps, regardless of higher-level product-specific logic.

## Inputs / Expected Context
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- No prior processing of these outputs in the current work order

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: foundational core/assembly required | provides: output:form_core and output:assemble_unit]
2. Run `form_core` tool to produce `output:form_core`
3. Run `assemble_unit` tool to produce `output:assemble_unit`

## Verification
- Confirm both `output:form_core` and `output:assemble_unit` are present in `available_outputs` after execution
- Ensure no work-unit exhaustion or irreversible failures occurred during processing

## Constraints / Guardrails
- These steps must be completed in sequence (form_core first)
- Cannot be skipped or reordered within this atomic capability
- Only applicable when these outputs are explicitly required by downstream workflows

## Output
- `output:form_core` (formed core)
- `output:assemble_unit` (assembly-station output)
