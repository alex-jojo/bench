---
name: multi-select-pr09-r03
description: |
  Supplier Application Check Applicability Rules with entity verification delegation
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks based on application attributes while delegating entity verification to a specialized skill.

## When to Use
When evaluating supplier applications, determine applicable checks based on attributes like settlement_channel, onsite_service, and supplier_tier.

## Inputs / Expected Context
- Application ID
- `data_access`, `settlement_channel`, `onsite_service`, `supplier_tier` attributes
- Applicant's name, credential, and account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always | provides: entity and account verification]
2. If `settlement_channel` is `platform`, inspect Check D (Platform payment authorization)
3. If `onsite_service` is `true`, inspect Check F (Onsite staff credentials)
4. Submit findings with evidence IDs and decide: use `request_changes` if any check has defective findings, otherwise `approve`
5. Complete all applicable checks even after defects

## Verification
Confirm entity verification is handled by the shared skill and other checks are applied based on attributes.

## Constraints / Guardrails
- Always requires entity verification through the shared skill
- Other checks depend on specific attribute combinations
- Must complete all applicable checks regardless of findings

## Output
Evidence IDs and findings for all applicable checks, with entity verification handled by the shared skill
