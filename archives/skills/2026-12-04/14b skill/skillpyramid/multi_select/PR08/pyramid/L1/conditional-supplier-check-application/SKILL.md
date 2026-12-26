---
name: conditional-supplier-check-application
description: |
  Apply supplier review checks based on public attributes with attribute-specific triggers
---

# Conditional Supplier Check Application

## Purpose
Apply supplier review checks conditionally based on public attributes (settlement_channel, data_access, onsite_service) with attribute-specific triggers for checks (C/D for settlement_channel, E for data_access, F for onsite_service) and unresolved cases for checks A/B requiring further validation

## When to Use
When reviewing supplier applications with known values for settlement_channel, data_access, onsite_service, supplier_tier, and settlement_region attributes

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, onsite_service, supplier_tier, settlement_region
- Available checks: A (entity identity), B (account ownership), C (direct settlement), D (platform payment), E (data terms), F (onsite staff)

## Workflow
1. Evaluate settlement_channel:
   - If "direct", apply check C (direct settlement documents)
   - If "platform", apply check D (platform payment authorization)
2. Evaluate data_access:
   - If "personal" or "anonymous", apply check E (data processing terms)
3. Evaluate onsite_service:
   - If true, apply check F (onsite staff credentials)
4. Always apply checks A (entity identity) and B (account ownership) pending validation
5. Submit report with findings for all applicable checks

## Verification
- Confirm checks C, D, E, F are applied based on attribute values
- Ensure checks A and B are included in all reviews pending attribute validation
- Verify report includes findings and evidence IDs for all applicable checks

## Constraints / Guardrails
- Check A (entity identity) requires further validation for attribute dependencies
- Check B (account ownership) requires further validation for attribute dependencies
- No check should be applied without proper attribute verification
- Always maintain separate records for unresolved checks A/B

## Output
A review report with findings for all applicable checks, including:
- Evidence IDs for each check
- Decision to approve or request changes based on findings
- Clear indication of unresolved checks requiring further validation
