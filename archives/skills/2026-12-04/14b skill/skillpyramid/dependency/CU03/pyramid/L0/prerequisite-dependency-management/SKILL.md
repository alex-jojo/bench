---
name: prerequisite-dependency-management
description: |
  Validate component installation order and prerequisites to prevent image voiding
---

# Prerequisite Dependency Management

## Purpose
Ensure components are installed in the correct sequence with validated dependencies to avoid irreversible image voiding during installation workflows

## When to Use
Before installing any component when dependencies are not explicitly documented in tool descriptions

## Inputs / Expected Context
- Available outputs from starting_stock
- Episode_completed_operations history
- Required_output specifications
- Remaining work units

## Workflow
1. [reuse skill: prerequisite-dependency-management | when: dependency validation needed | provides: sequential installation validation]
2. Inspect available_outputs and completed operations to identify missing prerequisites
3. Install missing components in sequential order based on inferred dependencies
4. Verify each installation step completes successfully
5. Submit only when all required outputs are confirmed in available_outputs

## Verification
Confirm no image voiding occurred and all required outputs are present without untested dependencies

## Constraints / Guardrails
- Never install components that are already present in starting_stock
- Avoid speculative installations of unrelated components
- Submit immediately when required_output is achieved
- With no work units left, installation has no effect

## Output
Valid work image with all required outputs ready and no unmet dependencies
