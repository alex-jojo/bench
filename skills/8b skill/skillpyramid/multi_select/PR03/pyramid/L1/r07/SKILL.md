---
name: multi-select-pr03-r07
description: |
  Supplier Application Review Rules with Check A delegation
---

# Supplier Application Review Rules

## Purpose
Determine applicable checks for supplier applications based on attribute values while delegating entity identity verification to a reusable skill.

## When to Use
When reviewing supplier applications with attributes: supplier_tier, settlement_region, settlement_channel, data_access, onsite_service.

## Inputs / Expected Context
- Application attributes: supplier_tier, settlement_region, settlement_channel, data_access, onsite_service
- Entity verification records
- Credential information

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. For Check B: If supplier_tier is premium, inspect account ownership
3. For Check E: If data_access is anonymous or personal, verify data processing terms
4. For Check F: If onsite_service is true, validate staff credentials
5. For Check C/D: Inspect based on settlement_channel (direct/platform) when applicable

## Verification
Confirm all required checks are applied based on attribute values. Check A must always be completed before other checks.

## Constraints / Guardrails
- Check A is mandatory for all applications
- Other checks depend on specific attribute combinations
- Defective findings in Check B do not affect applicability
- Budget limits apply to tool calls

## Output
Report with findings and evidence IDs for all applicable checks, using check-a-entity-identity for entity verification
