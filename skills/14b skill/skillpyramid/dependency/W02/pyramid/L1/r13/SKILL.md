---
name: dependency-w02-r13
description: |
  Assemble-Unit Prerequisite Dependency with Validation Reuse
---

# Assemble-Unit Prerequisite Dependency

## Purpose
Ensure `form_core` is completed before executing `assemble_unit` by delegating prerequisite validation to a shared atomic operation.

## When to Use
Before attempting `assemble_unit` when `form_core` has not been explicitly executed, to prevent "missing_processing_prerequisite" errors.

## Inputs / Expected Context
- Current `available_outputs` showing absence of `form_core`
- Knowledge that `assemble_unit` requires `form_core` as an input
- Remaining work units (must be ≥1 for processing)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. If validation confirms `form_core` is available, proceed with `assemble_unit`
3. If validation fails (e.g., `form_core` missing), halt execution to prevent workpiece scrapping

## Verification
Confirm `form_core` appears in `available_outputs` after validation succeeds. Use `inspect` to verify output availability before `assemble_unit`.

## Constraints / Guardrails
- Cannot bypass validation even if other outputs (e.g., `treat_core`) are present
- Must execute validation before any `assemble_unit` attempt
- Validation failure is irreversible once `assemble_unit` is attempted

## Output
Safe execution of `assemble_unit` after confirming `form_core` is available via prerequisite validation
