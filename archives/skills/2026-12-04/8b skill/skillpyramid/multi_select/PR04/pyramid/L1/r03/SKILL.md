---
name: multi-select-pr04-r03
description: |
  Apply conditional checks to supplier applications after entity identity verification
---

# Provisional Skill for Supplier Application Review

## Purpose
Execute conditional checks for supplier applications following mandatory entity identity verification.

## When to Use
For supplier applications requiring conditional check execution after confirming entity identity.

## Inputs / Expected Context
- Application ID
- Supplier attributes (settlement_channel, data_access, etc.)
- Credential records for entity verification

## Workflow
1. [reuse skill: check-entity-identity | when: name verification | provides: entity match confirmation]
2. Inspect Check E if `data_access == "personal"`:
   - Verify presence of purpose_limitation, access_control, and deletion terms
3. Skip Check C if `settlement_channel == "platform"`
4. Submit report with applicable checks and findings

## Verification
Confirm entity identity verification is complete and conditional checks have appropriate findings.

## Constraints / Guardrails
- Entity identity check is mandatory for all applications
- Conditional checks (E, C) follow defined attribute dependencies
- No attribute dependencies for entity identity verification

## Output
Evidence ID from entity identity verification and findings from applicable conditional checks
