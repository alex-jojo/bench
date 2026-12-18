---
name: multi-select-pr06-r14
description: |
  Provisional Skill: Supplier Application Review Rules with Entity Identity Verification
---

# Provisional Skill: Supplier Application Review Rules with Entity Identity Verification

## Purpose
Applies review rules to supplier applications, focusing on mandatory entity identity verification and conditional settlement checks.

## When to Use
When reviewing supplier applications that require entity identity verification (always required) and conditional checks based on settlement channel.

## Inputs / Expected Context
- Application ID
- Settlement channel (direct/platform)
- Applicant's entity name and credential
- Account owner's entity ID
- Applicant's entity ID
- Document number (if applicable)
- Authorization records (if applicable)

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. If `settlement_channel == "direct"`, inspect **Check C (Direct settlement documents)**:
   - Verify document number and issuer record
   - Confirm validity on application date
3. Submit report with findings from all applicable checks

## Verification
- Confirm completion of entity identity check (A) with valid evidence IDs
- Validate conditional checks (C) against settlement channel value
- Ensure report includes all applicable checks with correct findings

## Constraints / Guardrails
- Entity identity check (A) must be performed regardless of other attributes
- Conditional checks (C) only execute when settlement_channel is "direct"
- No evidence provided for platform payment (D), data processing (E), or onsite credentials (F) in this trajectory

## Output
- Report with findings from:
  - Check A (Entity identity)
  - Check C (Direct settlement documents) if applicable
- Decision: approve or request_changes based on findings consistency
