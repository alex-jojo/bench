---
name: multi-select-pr08-r20
description: |
  Supplier Application Check Applicability Rules with Reused Mandatory Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Provides applicability rules for supplier application checks, reusing mandatory entity identity (A) and account ownership (B) verification from a lower-level skill.

## When to Use
- When determining applicable checks for supplier applications
- When `settlement_channel == "direct"` (Check C)
- When `data_access == "personal"` (Check E)
- When `onsite_service == true` (Check F)

## Inputs / Expected Context
- Application ID
- Settlement region (domestic/overseas)
- Settlement channel (direct/platform)
- Data access level (none/anonymous/personal)
- Onsite service status (true/false)
- Applicant's name and credential name
- Applicant's entity ID and account owner's entity ID

## Workflow
1. **Mandatory Checks (A and B)**  
   [reuse skill: always-required-checks-a-b | when: mandatory checks | provides: A and B]  
   - Automatically apply entity identity (A) and account ownership (B) verification using the lower-level skill.

2. **Conditional Checks**  
   - **Check C**: If `settlement_channel == "direct"`, inspect direct settlement documents.  
   - **Check E**: If `data_access == "personal"`, inspect data processing terms.  
   - **Check F**: If `onsite_service == true`, inspect onsite staff credentials.

3. **Submit Report**  
   - Include findings from all applicable checks (A, B, and conditionally C/E/F) with their evidence IDs.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Verification
- Confirm mandatory checks (A and B) are delegated to the lower-level skill.  
- Ensure conditional checks (C, E, F) are applied based on attribute values.  
- Validate that all applicable checks have valid findings (no defective material).

## Constraints / Guardrails
- **Mandatory Checks**: A and B are always required and cannot be skipped.  
- **Conditional Checks**: C, E, and F depend on specific attribute values.  
- **No Attribute Dependencies**: Mandatory checks (A and B) are not tied to other attributes.  
- **Material Quality**: Defective findings in conditional checks require `request_changes` but do not invalidate the mandatory checks.

## Output
- Findings for Check A, B, and conditionally C/E/F with evidence IDs from successful inspections.  
- Decision: `approve` or `request_changes` based on findings.
