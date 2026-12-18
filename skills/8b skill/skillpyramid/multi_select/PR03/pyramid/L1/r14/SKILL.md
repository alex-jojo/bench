---
name: multi-select-pr03-r14
description: |
  Evaluate supplier applications with mandatory entity verification and conditional checks
---

# Provisional Skill for Supplier Application Review

## Purpose
Evaluate supplier applications by inspecting required checks based on application attributes, with unconditionally required Check A delegated to a shared skill.

## When to Use
For supplier applications requiring mandatory identity verification (Check A) and conditional checks for account ownership (Check B) and onsite staff credentials (Check F).

## Inputs / Expected Context
- Application attributes: settlement_channel, supplier_tier, onsite_service
- Entity verification records
- Credential names

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]
2. If `supplier_tier == "standard"`, inspect **Check B** (Account ownership)
3. If `onsite_service == true`, inspect **Check F** (Onsite staff credentials)
4. Submit report with all applicable checks and findings

## Verification
Confirm Check A is always applied, Check B when tier is standard, and Check F when onsite service is required.

## Constraints / Guardrails
- Check A must be applied unconditionally for all applications
- Check B depends on supplier_tier == "standard"
- Check F depends on onsite_service == true
- No attribute dependencies beyond specified conditions

## Output
Evidence of identity verification, account ownership, and onsite credentials as applicable
