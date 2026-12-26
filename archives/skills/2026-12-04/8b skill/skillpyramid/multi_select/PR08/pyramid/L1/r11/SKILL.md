---
name: multi-select-pr08-r11
description: |
  Supplier Application Check Applicability Rules with Reused Settlement Channel Logic
---

# Supplier Application Check Applicability Rules with Reused Settlement Channel Logic

## Purpose
Applies applicability rules for supplier checks A-F, reusing a shared skill to determine check C or D applicability based on settlement_channel.

## When to Use
Use this skill when evaluating supplier applications with defined attributes, particularly when determining applicability of checks C (Direct Settlement Documents) and D (Platform Payment Authorization) through a shared reusable component.

## Inputs / Expected Context
- settlement_channel: string ("direct" or "platform")
- data_access: string ("none", "anonymous", or "personal")
- onsite_service: boolean (true or false)

## Workflow
1. **Always Inspect Checks A and B**  
   [reuse skill: settlement-channel-check-applicability | when: settlement_channel is known | provides: check C or D applicability]  
   This shared skill handles check applicability logic for settlement_channel values.

2. **Conditional Inspections for Other Checks**  
   - Inspect **E (Data processing terms)** if `data_access != "none"`.  
   - Inspect **F (Onsite staff credentials)** if `onsite_service == true`.  

3. **Submit Report**  
   - Include findings and evidence IDs from successful inspections.  
   - Use `approve` if all applicable checks are consistent; otherwise, request changes.

## Verification
- Confirm that checks A and B are always inspected.  
- Validate that the shared skill correctly identifies check C or D applicability based on `settlement_channel`.  
- Ensure conditional inspections for E and F follow their respective attribute rules.

## Constraints / Guardrails
- **Shared Part**: This skill delegates check C/D applicability to the `settlement-channel-check-applicability` skill.  
- **Scope**: Only handles checks A, B, C, D; other checks (E, F) require separate evaluation.  
- **Attribute Dependency**: Requires complete `settlement_channel`, `data_access`, and `onsite_service` values for proper evaluation.  

## Output
- A report with findings and evidence IDs for all applicable checks.  
- Decision: `approve` or `request_changes` based on inspection consistency.
