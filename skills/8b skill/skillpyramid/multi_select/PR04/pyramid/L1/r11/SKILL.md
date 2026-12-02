---
name: multi-select-pr04-r11
description: |
  Supplier Application Review Rules with Check A delegated to check-entity-identity
---

# Supplier Application Review Rules

## Purpose
Apply review checks to supplier applications based on predefined applicability rules, delegating entity identity verification to a shared skill.

## When to Use
When reviewing supplier applications with the following conditions:
- Always require entity identity verification (Check A)
- Apply Check B when supplier_tier is premium and settlement_channel is platform
- Apply Check F when onsite_service is true

## Inputs / Expected Context
- Application attributes: supplier_tier, settlement_channel, settlement_region, data_access, onsite_service
- Credential verification records
- Entity ID records
- Staff credential records

## Workflow
[reuse skill: check-entity-identity | when: Always required | provides: Entity identity verification]
1. Verify entity identity using check-entity-identity
2. If supplier_tier is premium and settlement_channel is platform, apply Check B
3. If onsite_service is true, apply Check F
4. For other checks (C, D, E), apply based on additional evidence from other trajectories

## Verification
Confirm entity identity verification is complete and check findings for consistency. For other checks, verify findings against material evidence.

## Constraints / Guardrails
- Must always perform entity identity verification
- Check B and F have conditional applicability
- Other checks require additional evidence from other trajectories
- Defective material does not affect applicability of required checks

## Output
Report with findings from applicable checks and decision (approve/request_changes)
