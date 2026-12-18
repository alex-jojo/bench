---
name: multi-select-pr09-r17
description: |
  Supplier Application Review Rules with Entity Verification Reuse
---

# Supplier Application Review Rules

## Purpose
Guide reviewers through mandatory entity verification checks and conditional payment-related inspections for supplier applications using a shared entity verification skill.

## When to Use
For all supplier applications, with special focus on entity verification (always required) and platform payment settlements (conditional).

## Inputs / Expected Context
- Application ID
- Settlement channel type (direct/platform)
- Data access level (none/anonymous/personal)
- Onsite service requirement (true/false)
- Supplier tier (standard/premium)

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always required | provides: entity verification]
2. If settlement_channel == "platform":
   - Inspect Check D (Platform Payment Authorization)
3. For other checks:
   - Inspect based on attribute combinations (data_access, onsite_service, supplier_tier)
4. Submit report with all applicable checks, using findings and evidence IDs
5. Approve if all required checks pass, otherwise request changes

## Verification
Confirm entity verification checks are always applied and conditional checks align with attribute values. Validate no attribute dependencies affect the mandatory checks.

## Constraints / Guardrails
- Entity identity (A) and account ownership (B) checks are always required
- Conditional checks (D-F) depend on specific attribute combinations
- Must complete mandatory checks before conditional inspections
- No attribute dependencies for core entity verification

## Output
Evidence IDs and findings for all applicable checks, with clear indication of mandatory vs conditional requirements
