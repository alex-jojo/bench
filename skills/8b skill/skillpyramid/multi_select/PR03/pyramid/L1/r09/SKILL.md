---
name: multi-select-pr03-r09
description: |
  Apply supplier application check applicability rules with mandatory entity verification
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are required for supplier applications based on attribute values and mandatory entity verification.

## When to Use
When evaluating supplier applications with attributes: settlement_channel, onsite_service, data_access, and supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_channel, onsite_service, data_access, supplier_tier
- Entity verification record containing applicant name and credential name

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
   - Verify applicant's name matches entity credential name
   - Required for all applications regardless of attributes

2. Evaluate other checks based on attributes:
   - Check D (Platform Payment Authorization) if settlement_channel == "platform"
   - Check F (Onsite Staff Credentials) if onsite_service == true
   - Check C (Direct Settlement Documents) if settlement_channel == "direct"
   - Check E (Data Processing Terms) if data_access != "none"
   - Check B (Account Ownership) if account_owner_entity_id == applicant_entity_id

3. Submit report with all applicable checks and findings

## Verification
Confirm entity identity verification is completed before evaluating other checks. Validate attribute-based applicability rules for each check.

## Constraints / Guardrails
- Entity verification is unconditional and must be completed first
- Attribute-based checks require exact matching of public attributes
- Material-level validations (like entity IDs) may require additional inspection

## Output
Applicability determination for checks D-F, with findings and evidence IDs for all completed checks
