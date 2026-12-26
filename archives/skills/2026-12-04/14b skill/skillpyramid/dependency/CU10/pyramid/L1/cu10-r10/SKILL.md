---
name: dependency-cu10-cu10-r10
description: |
  Verify PDF installation prerequisites using shared verification sequence
---

# PDF Installation Dependency Check

## Purpose
Confirm required components and dependencies are met before installing `pdf_ready` via standardized verification

## When to Use
Before attempting to install `pdf_ready` to ensure all prerequisites are explicitly satisfied

## Inputs / Expected Context
- available_outputs list
- Target component: `pdf_ready`
- Starting_stock state
- Remaining work units

## Workflow
[reuse skill: prerequisite-verification-sequence | when: before installing pdf_ready | provides: confirmed prerequisite readiness]
1. Confirm verification sequence outputs readiness for `pdf_ready` installation
2. Proceed with installation only if verification confirms all prerequisites are met

## Verification
Confirm shared verification sequence outputs confirmed readiness for `pdf_ready` installation

## Constraints / Guardrails
- Always use shared verification sequence before installation attempts
- Do not assume dependencies are met without explicit confirmation
- Respect work unit availability as validated by the shared sequence

## Output
Confirmed readiness of all required prerequisites for `pdf_ready` installation via shared verification process
