---
name: dependency-cu10-cu10-r20
description: |
  Install Text component with prerequisite verification delegation
---

# Text Installation with Prerequisite Verification

## Purpose
Install the Text component after delegating prerequisite verification to a shared sequence

## When to Use
When installing the Text component to ensure all prerequisites are met through a standardized verification process

## Inputs / Expected Context
- Available outputs list
- Target component: `install_text`
- Starting_stock state
- Remaining work units

## Workflow
1. [reuse skill: prerequisite-verification-sequence | when: before installation | provides: prerequisite confirmation]
2. Execute `install_text` only if verification confirms `runtime_ready` is present and no conflicts exist
3. Confirm `text_ready` is produced without voiding the image

## Verification
Confirm `text_ready` is successfully produced after prerequisite verification and installation

## Constraints / Guardrails
- Always use [reuse skill: prerequisite-verification-sequence] before installing any component
- Never install components with unverified prerequisites
- Ensure work units are available before attempting installation

## Output
Confirmed `text_ready` production after prerequisite verification and installation
