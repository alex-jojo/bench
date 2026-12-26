---
name: multi-select-pr04-r09
description: |
  Provisional Skill: Supplier Application Review Applicability Rules with Entity Identity Check
---

# Provisional Skill: Supplier Application Review Applicability Rules  

## Purpose
Determine applicable checks for supplier application reviews using entity identity verification as a mandatory prerequisite.

## When to Use
When reviewing supplier applications, always perform entity identity verification first. Subsequent checks depend on attributes like settlement_channel, onsite_service, and data_access.

## Inputs / Expected Context
- Application attributes: settlement_channel, settlement_region, data_access, onsite_service, supplier_tier
- Credential records for entity identity verification

## Workflow
1. [reuse skill: check-entity-identity | when: Always required | provides: Entity identity verification]
2. Evaluate account ownership (Check B) as a mandatory prerequisite
3. For direct settlements (settlement_channel == "direct"), inspect direct settlement documents (Check C)
4. For onsite services (onsite_service == true), verify staff credentials (Check F)
5. Inspect platform payment authorization (Check D) if settlement_channel == "platform" or settlement_region == "overseas"
6. Review data processing terms (Check E) if data_access != "none"

## Verification
Confirm all mandatory checks (A, B) are completed. For conditional checks (C, D, E, F), verify attribute-based applicability through inspection findings.

## Constraints / Guardrails
- Entity identity verification (Check A) is always required
- No attribute dependencies for checks A and B
- Conditional checks depend on specific attribute values
- Defective material does not affect applicability determination

## Output
Report with findings from applicable checks, using evidence IDs from successful inspections. Use request_changes if any findings are defective; otherwise, approve.
