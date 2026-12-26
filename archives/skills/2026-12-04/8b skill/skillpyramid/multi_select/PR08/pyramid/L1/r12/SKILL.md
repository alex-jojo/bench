---
name: multi-select-pr08-r12
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks (A, E) apply based on supplier attributes and reuse the settlement-channel-check-applicability skill for C/D checks.

## When to Use
Use this skill when evaluating applications with defined `data_access`, `supplier_tier`, and `settlement_channel` attributes.

## Inputs / Expected Context
- data_access: string ("none", "anonymous", or "personal")
- supplier_tier: string ("standard" or "premium")
- settlement_channel: string ("direct" or "platform")

## Workflow
1. **Check E (Data processing terms)**  
   - If `data_access = "anonymous"` **and** `supplier_tier = "premium"`, inspect Check E.  
   - [reuse skill: settlement-channel-check-applicability | when: settlement_channel is defined | provides: check C or D applicability]  
     - If the reused skill returns check_id "C", inspect **Check C**.  
     - If the reused skill returns check_id "D", inspect **Check D**.  

2. **Check A (Entity identity)**  
   - If `supplier_tier = "premium"`, inspect Check A.  

3. **Submit findings** with evidence IDs from inspections.  

## Verification
Confirm the `data_access`, `supplier_tier`, and `settlement_channel` values. Validate that inspections for applicable checks include proper findings and evidence IDs.

## Constraints / Guardrails
- Requires complete `data_access`, `supplier_tier`, and `settlement_channel` attributes for proper evaluation.
- Does not handle checks B (Account ownership) or F (Onsite staff credentials) due to lack of observations.

## Output
- check_id: "E", "A", "C", or "D" based on attribute values
- finding: result of inspection (e.g., "valid", "inconsistent")
- evidence_id: identifier from inspection material
