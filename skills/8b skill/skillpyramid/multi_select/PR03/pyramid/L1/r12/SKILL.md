---
name: multi-select-pr03-r12
description: |
  Supplier Application Review Rules with Check A reuse
---

# Supplier Application Review Rules

## Purpose
Apply conditional checks to supplier applications, with Check A as an unconditional prerequisite for all applications.

## When to Use
When reviewing supplier applications that require entity identity verification as a mandatory first step, followed by conditional checks based on application attributes.

## Inputs / Expected Context
- Application ID
- Applicant name
- Credential name
- Entity ID
- Settlement channel/region
- Data access level
- Onsite service status
- Supplier tier

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity name verification] - Verify applicant name matches credential
2. Check B (Account ownership) - Verify entity ID match
3. Check E (Data processing terms) - Required when data_access == "personal"
4. Conditionally inspect C/D/F based on attributes:
   - C: If settlement_channel == "direct"
   - D: If settlement_channel == "platform"
   - F: If onsite_service == true
5. Submit report with all applicable checks and findings

## Verification
Confirm all required checks are completed with valid evidence IDs. Verify conditional checks align with attribute values.

## Constraints / Guardrails
- Check A is mandatory prerequisite with no attribute dependencies
- Other checks have conditional applicability based on attributes
- Must inspect all applicable checks before submitting report
- Cannot skip Check A or B without explicit policy exception

## Output
Report with check findings, evidence IDs, and approval/request_changes decision
