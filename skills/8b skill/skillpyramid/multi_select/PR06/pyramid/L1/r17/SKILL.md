---
name: multi-select-pr06-r17
description: |
  Supplier Application Check Applicability Rules with Shared Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks apply to a supplier application based on its attributes, reusing shared entity verification checks for all applications.

## When to Use
When evaluating supplier applications, this skill identifies applicable checks using attribute-based conditions while reusing entity identity and account ownership verification checks.

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service
- Entity/credential information for identity verification
- Account owner entity ID

## Workflow
1. [reuse skill: check-a-entity-identity | when: always required | provides: entity identity and account ownership verification]
2. If settlement_channel is "direct", inspect Check C (Direct settlement documents)
3. If settlement_channel is "platform", inspect Check D (Platform payment authorization)
4. If data_access is "personal" or supplier_tier is "premium", inspect Check E (Data processing terms)
5. If onsite_service is true, inspect Check F (Onsite staff credentials)

## Verification
- Confirm entity verification checks (A/B) are completed with consistent findings
- Validate conditional checks (C/D/E/F) against their respective attribute triggers
- Ensure all applicable checks are inspected before submitting findings

## Constraints / Guardrails
- Always requires entity identity (A) and account ownership (B) checks
- Conditional checks (C/D/E/F) depend on specific attributes as defined
- No attribute combinations affect the shared checks' applicability

## Output
- Findings from entity verification checks (A/B) and applicable conditional checks (C/D/E/F)
- Evidence IDs for all inspected checks
