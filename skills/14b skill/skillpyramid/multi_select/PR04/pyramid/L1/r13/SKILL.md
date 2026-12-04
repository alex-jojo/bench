---
name: multi-select-pr04-r13
description: |
  Provisional Skill for Supplier Review Application with Reused Applicability Logic
---

# Provisional Skill for Supplier Review Application

## Purpose
Apply supplier review checks based on public attributes using a reusable applicability determination system, while addressing unresolved edge cases.

## When to Use
When reviewing supplier applications with known public attributes (settlement_channel, data_access, etc.) and unresolved check dependencies.

## Inputs / Expected Context
- Application's public attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Supplier application ID
- Access to inspection tools and historical records

## Workflow
1. [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of applicable check IDs]
2. For each check identified by the shared skill:
   - If Check D (Platform payment authorization): Confirm settlement_channel is "platform"
   - If Check E (Data processing terms): Confirm data_access is "personal"
   - If Check F (Onsite staff credentials): Verify onsite_service is true
   - If Check B (Account ownership): Tentatively apply when supplier_tier is "premium"
   - If Check C (Direct settlement documents): Tentatively apply when settlement_region is "overseas" or settlement_channel is "direct"
   - If Check A (Entity identity): Unconditionally inspect but note dependency on non-public attribute (supplier_name)

3. Submit report with findings from all applicable checks:
   - Include only checks with confirmed applicability
   - Request changes if any applicable check has defective findings
   - Approve if all applicable checks are consistent

## Verification
- Confirm shared skill correctly identifies checks based on public attributes
- Validate that unresolved cases (Check A's supplier_name dependency, Check B's supplier_tier rule) are documented
- Ensure all known attribute-check relationships are covered in the workflow

## Constraints / Guardrails
- Does not handle check-specific inspection logic, only applicability determination
- Tentative rules for Check A and B require further validation
- Does not account for attribute combinations that may affect applicability
- Must explicitly document unresolved cases in the report

## Output
Supplier review report with findings for applicable checks, including unresolved case notes if present

## Unresolved Cases
- **Check A**: Depends on `supplier_name` (non-public attribute) despite shared skill's public attribute focus
- **Check B**: Tentative rule based on `supplier_tier: premium` requires validation
- **Check C**: Tentative rule based on `settlement_region: overseas` needs confirmation
- **Check F**: Onsite_service condition may require additional verification parameters
