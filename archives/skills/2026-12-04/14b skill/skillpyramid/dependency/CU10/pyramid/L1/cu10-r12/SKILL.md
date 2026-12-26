---
name: dependency-cu10-cu10-r12
description: |
  Preview Installation Dependency Analysis with Prerequisite Verification via Shared Sequence
---

# Preview Installation Dependency Analysis with Prerequisite Verification

## Purpose
Confirm prerequisite readiness for preview_ready installation using a shared verification sequence before proceeding with component installation

## When to Use
When preparing to install preview_ready and needing to validate dependencies through [reuse skill: prerequisite-verification-sequence | when: before installing preview_ready | provides: confirmed readiness of prerequisites]

## Inputs / Expected Context
- available_outputs list
- Target component: preview_ready
- Starting_stock state
- Remaining work units

## Workflow
1. Use [reuse skill: prerequisite-verification-sequence | when: before installing preview_ready | provides: confirmed readiness of prerequisites] to validate:
   - Availability of required dependencies
   - Installation order compliance
   - No redundant installations
   - Sufficient work units
2. If verification succeeds, proceed with installing preview_ready
3. If verification fails, terminate order to avoid permanent image void

## Verification
Confirm prerequisite-verification-sequence returns confirmed readiness of all required prerequisites for preview_ready installation

## Constraints / Guardrails
- Always use prerequisite-verification-sequence before attempting preview_ready installation
- Never bypass dependency checks through manual assumptions
- Respect output from prerequisite-verification-sequence as final authority
- Terminate immediately if verification sequence identifies conflicts

## Output
Confirmed readiness of prerequisites for preview_ready installation via prerequisite-verification-sequence validation
