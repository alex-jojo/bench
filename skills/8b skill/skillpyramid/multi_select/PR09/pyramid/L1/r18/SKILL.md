---
name: multi-select-pr09-r18
description: |
  Supplier Application Check Applicability Rules with entity verification delegated
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are applicable for supplier applications using attribute-based rules while delegating core entity verification to a shared skill.

## When to Use
When evaluating supplier applications according to the organization's fixed review policy.

## Inputs / Expected Context
- Application ID
- Supplier attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always required | provides: entity verification]
2. Inspect Check E (Data processing terms) when data_access = "personal"
3. Inspect Check F (Onsite staff credentials) when onsite_service = true
4. Inspect Check C (Direct settlement documents) when settlement_channel = "direct"
5. Inspect Check D (Platform payment authorization) when settlement_channel = "platform"
6. Submit report with all applicable checks and findings

## Verification
Confirm shared checks are delegated and attribute-dependent checks are applied based on conditions.

## Constraints / Guardrails
- Core entity checks must be completed before other checks
- Attribute dependencies for non-core checks must be explicitly verified
- No assumptions about check requirements beyond documented rules

## Output
Evidence IDs and findings for all applicable checks, with core checks delegated to shared skills
