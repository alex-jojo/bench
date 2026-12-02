---
name: supplier-application-review-rules
description: |
  Evaluates supplier applications using reusable settlement channel checks and task-specific rules
---

# Supplier Application Review Rules

## Purpose
Determines applicable checks for supplier applications using reusable settlement channel logic and task-specific criteria.

## When to Use
Use this skill when reviewing supplier applications with settlement_channel, onsite_service, data_access, and supplier_tier attributes.

## Inputs / Expected Context
- settlement_channel: "direct" or "platform"
- onsite_service: true or false
- data_access: none, anonymous, or personal
- supplier_tier: standard or premium

## Workflow
1. **Determine Applicable Check (C/D)**  
   [reuse skill: settlement-channel-check-applicability | when: settlement_channel is specified | provides: check applicability for C/D]  
   - This skill resolves which of checks C or D applies based on settlement_channel

2. **Check F (Onsite Staff Credentials)**  
   - Apply when `onsite_service` is true  
   - Verify staff member's employer and credential validity

3. **Check E (Data Processing Terms)**  
   - Apply when `data_access` is personal  
   - Confirm purpose limitations, access controls, and deletion terms

4. **Check A (Entity Identity)**  
   - Always apply but no attribute correlation observed  
   - May depend on unobserved attributes like supplier_tier

5. **Check B (Account Ownership)**  
   - Always apply but no attribute correlation observed  
   - May depend on unobserved attributes like supplier_tier

## Verification
Confirm checks are applied based on settlement_channel (C/D), onsite_service (F), and data_access (E). Validate reuse skill references and inspection outcomes.

## Constraints / Guardrails
- Requires complete settlement_channel attribute for C/D applicability
- No attribute correlation observed for A/B
- Does not handle other checks (C, D, E, F) beyond defined rules

## Output
- Applicable check_id, finding, and evidence_id from inspections
- "request_changes" if any check has defective findings
- Only applicable checks included in the report
