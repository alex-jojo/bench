---
name: multi-select-pr08-r01
description: |
  Supplier application review with settlement channel check delegation
---

# Supplier Application Review with Settlement Channel Check Delegation

## Purpose
Evaluates supplier applications by determining applicable checks based on attributes, delegating settlement-channel-specific checks to a reusable skill.

## When to Use
Use this skill when reviewing supplier applications with defined attributes (supplier_tier, settlement_channel, data_access, onsite_service).

## Inputs / Expected Context
- supplier_tier: "standard" or "premium"
- settlement_channel: "direct" or "platform"
- data_access: "none", "anonymous", or "personal"
- onsite_service: boolean

## Workflow
1. **Check B (Account ownership)**  
   - Apply if `supplier_tier = "premium"`  
   - [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check_id and evidence_id for C/D]

2. **Check E (Data processing terms)**  
   - Apply if `data_access = "personal"`  
   - [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check_id and evidence_id for C/D]

3. **Check A (Entity identity)**  
   - Always apply  
   - Inspect regardless of attributes  

4. **Check F (Onsite staff credentials)**  
   - Apply if `onsite_service = true`  
   - Inspect regardless of attributes  

5. **Check C/D (Settlement channel-specific)**  
   - Delegated to `settlement-channel-check-applicability`  
   - This skill handles direct/platform differentiation and inspection

## Verification
Confirm attribute values and ensure proper delegation to the shared skill for settlement-channel checks. Validate that other checks (A, B, E, F) follow their defined rules.

## Constraints / Guardrails
- Requires complete attribute definitions for proper evaluation
- Delegates C/D checks to specialized skill; handles other checks internally
- Does not support mixed settlement_channel values

## Output
- check_id: "A", "B", "E", or "F" based on attribute values
- finding: inspection result with evidence_id from material
- decision: "approve" or "request_changes" based on findings
