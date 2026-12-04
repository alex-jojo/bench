---
name: determine-check-applicability-based-on-attributes
description: |
  Determine which supplier review checks are applicable based on public attributes
---

# Determine Check Applicability Based on Public Attributes

## Purpose
Evaluate public attributes (settlement_channel, data_access, onsite_service, supplier_tier, settlement_region) to identify which supplier review checks should be inspected for a given application.

## When to Use
Before inspecting any checks, when determining which checks are required based on the application's public attributes.

## Inputs / Expected Context
- Application's public attributes: settlement_channel, data_access, onsite_service, supplier_tier, settlement_region

## Workflow
1. Evaluate settlement_channel:
   - If "direct", include Check C (Direct settlement documents)
   - If "platform", include Check D (Platform payment authorization)

2. Evaluate data_access:
   - If "personal" or "anonymous", include Check E (Data processing terms)

3. Evaluate onsite_service:
   - If true, include Check F (Onsite staff credentials)

4. Evaluate supplier_tier:
   - If "premium", include Check B (Account ownership) [tentative rule]

5. Evaluate settlement_region:
   - If "overseas", include Check C (Direct settlement documents) [tentative rule]

6. Include Check A (Entity identity) unconditionally [tentative rule]

## Verification
- Confirm that the logic correctly maps attribute values to check applicability as documented in the source skills
- Validate that all known attribute-check relationships are covered

## Constraints / Guardrails
- Does not handle check-specific inspection logic, only applicability determination
- Tentative rules for Check A and B require further validation
- Does not account for attribute combinations that may affect applicability

## Output
List of check IDs that should be inspected based on the application's public attributes
