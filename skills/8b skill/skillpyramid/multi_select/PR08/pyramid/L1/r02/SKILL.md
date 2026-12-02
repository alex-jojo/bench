---
name: multi-select-pr08-r02
description: |
  Supplier Application Review Rules with Reuse
---

# Supplier Application Review Rules

## Purpose
Applies review rules to determine applicable checks for supplier applications, delegating settlement-channel-specific checks to a reusable skill.

## When to Use
Use this skill when reviewing supplier applications with attributes that determine check applicability (e.g., settlement_channel, data_access, supplier_tier).

## Inputs / Expected Context
- settlement_channel: "direct" or "platform"
- data_access: "none", "anonymous", or "personal"
- supplier_tier: "standard" or "premium"
- onsite_service: true or false

## Workflow
1. **Determine Applicability:**  
   - Use [reuse skill: settlement-channel-check-applicability | when: settlement_channel is "direct" or "platform" | provides: check applicability based on settlement_channel] to identify whether Check C or D applies.  
   - Evaluate other checks based on these rules:  
     - Check B (Account Ownership) applies if `supplier_tier` is **standard**.  
     - Check E (Data Processing Terms) applies if `data_access` is **anonymous**.  
     - Check F (Onsite Staff Credentials) applies if `onsite_service` is **true**.  

2. **Inspect Applicable Checks:**  
   - For each applicable check, use `inspect(application_id, check_id)` to verify requirements.  
   - Record findings and evidence IDs from successful inspections (reward 1).  

3. **Submit Report:**  
   - Use `submit_report(application_id, report)` with all applicable checks, findings, and evidence IDs.  
   - If any applicable check has a defective finding (e.g., `account_owner_mismatch`), set `decision` to **request_changes**.  
   - Otherwise, submit **approve**.

## Verification
Confirm that:  
- The correct checks (C/D, B, E, F) are applied based on attributes.  
- Reuse of `settlement-channel-check-applicability` handles C/D logic.  
- All findings and evidence IDs are properly documented.

## Constraints / Guardrails
- Only valid for known `settlement_channel`, `data_access`, and `supplier_tier` values.  
- Requires complete attribute data for accurate applicability determination.  
- Does not handle checks outside the defined rules (e.g., Check A).

## Output
- Report with applicable checks, findings, and evidence IDs.  
- Decision: "approve" or "request_changes" based on defect presence.
