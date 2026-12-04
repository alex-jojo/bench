---
name: dependency-w04-r11
description: |
  Delegate to core-processing to generate prerequisites for downstream operations
---

# Core-Processing Delegation for Downstream Prerequisites

## Purpose
Delegate execution of core-forming and treatment to the `core-processing` skill to generate required `output:form_core` and `output:treat_core` outputs for downstream operations like joint activation and assembly

## When to Use
When downstream operations require `output:form_core` and `output:treat_core` that have not yet been generated through core-processing

## Inputs / Expected Context
- Workpiece with raw core material (no prior processing)
- No pre-existing `output:form_core` or `output:treat_core`
- Core-processing has not yet been executed

## Workflow
1. [reuse skill: core-processing | when: core-forming and treatment required | provides: form_core and treat_core outputs]
2. Verify availability of `output:form_core` and `output:treat_core` through inspection

## Verification
- Confirm both `output:form_core` and `output:treat_core` are present in available_outputs
- Ensure core-processing was completed without repeated attempts (which would scrap the workpiece)

## Constraints / Guardrails
- Core-processing must be completed before any downstream operations requiring its outputs
- Reusing core-processing replaces direct form_core execution to avoid prerequisite failures
- Cannot proceed if core-processing has already failed or been repeated

## Output
- Confirmation that `output:form_core` and `output:treat_core` are available for downstream use
