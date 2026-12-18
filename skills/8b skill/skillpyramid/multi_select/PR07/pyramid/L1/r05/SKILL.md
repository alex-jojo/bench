---
name: multi-select-pr07-r05
description: |
  Supplier Application Review Rules with Reused Entity Checks
---

# Supplier Application Review Rules

## Purpose
Evaluate supplier applications using mandatory entity checks and task-specific validations for conditional requirements.

## When to Use
- For standard-tier supplier applications
- When entity verification and conditional checks are required
- After initial entity validation (A/B) for platform-specific requirements

## Inputs / Expected Context
- Application ID
- Supplier tier (standard/premium)
- Settlement channel (direct/platform)
- Data access level (none/anonymous/personal)
- Onsite service requirement (true/false)

## Workflow
1. [reuse skill: always-required-checks | when: entity verification | provides: mandatory identity/ownership checks]
   - Execute Check A (Entity Identity) and Check B (Account Ownership) independently
   - Use findings from shared skill for decision logic

2. **Check D (Platform payment authorization)**  
   - Applicable when `settlement_channel` is `platform`  
   - Use `inspect(application_id, "D")` to verify authorizing entity and signature  

3. **Check E (Data processing terms)**  
   - Applicable when `data_access` is `anonymous`  
   - Use `inspect(application_id, "E")` to confirm purpose limitations and deletion terms  

4. **Decision Making**  
   - If any check (A/B/D/E) has defective findings: `request_changes`  
   - If all checks pass: `approve`  

## Verification
- Confirm entity checks (A/B) are independent of other attributes  
- Validate conditional checks (D/E) align with settlement_channel/data_access  
- Ensure decision logic uses findings from all applicable checks  

## Constraints / Guardrails
- **Mandatory**: Always execute A/B for all applications  
- **Attribute Independence**: A/B are entity-based, not dependent on tier/channel/access  
- **Order Dependency**: A/B must precede conditional checks (D/E)  

## Output
- `check_id`: "A", "B", "D", "E" (from shared/conditional checks)  
- `finding`: "consistent" or "mismatch" (for A/B), validation status (for D/E)  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
