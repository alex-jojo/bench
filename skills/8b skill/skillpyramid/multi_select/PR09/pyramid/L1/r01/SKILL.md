---
name: multi-select-pr09-r01
description: |
  Supplier application review rules with entity verification reuse
---

# Supplier Application Review Rules

## Purpose
Review supplier applications using standardized checks, delegating entity verification to a shared skill.

## When to Use
For all supplier applications requiring review according to the organization's fixed policy.

## Inputs / Expected Context
- Application ID
- Supplier attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier)
- Applicant credentials and account ownership details

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always required | provides: entity verification]
2. Inspect Check E (Data processing terms) when `data_access == "personal"` and `supplier_tier == "standard"`
3. Inspect Check C (Direct settlement documents) if `settlement_channel == "direct"`
4. Inspect Check D (Platform payment authorization) if `settlement_channel == "platform"`
5. Inspect Check F (Onsite staff credentials) if `onsite_service == true`
6. Submit report with all applicable checks and findings

## Verification
Confirm entity verification is handled by the shared skill and other checks are applied based on attribute conditions.

## Constraints / Guardrails
- Always requires entity verification through the shared skill
- Other checks depend on specific attribute combinations
- Must complete entity checks before proceeding to other validations

## Output
Evidence IDs and findings for all applicable checks, with entity verification handled by the shared skill
