---
name: multi-select-pr03-r19
description: |
  Supplier Application Review Rules with Check A Reuse
---

# Supplier Application Review Rules

## Purpose
Determine applicable checks for supplier applications using attribute-based conditions and reusable components.

## When to Use
When reviewing supplier applications with attributes like settlement_channel, data_access, and onsite_service.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Entity verification records
- Material handles for inspection

## Workflow
[reuse skill: check-a-entity-identity | when: Always required | provides: Entity identity verification]
1. **Check A (Entity Identity)**  
   - Always required.  
   - Evidence: Trajectory R19, Step 4 (reward 1).  
   - Public Attributes: No direct dependency on attributes.

2. **Check B (Account Ownership)**  
   - Applicable when entity ID mismatch exists.  
   - Evidence: Trajectory R19, Step 3 (reward 1).  
   - Public Attributes: Not directly tied to listed attributes.

3. **Check C (Direct Settlement Documents)**  
   - Inapplicable when settlement_channel is direct.  
   - Evidence: Trajectory R19, Step 5 (reward 0).  

4. **Check D (Platform Payment Authorization)**  
   - Inapplicable when settlement_channel is direct.  
   - Evidence: Trajectory R19, Step 6 (reward 0).  

5. **Check E (Data Processing Terms)**  
   - Applicable when data_access is personal.  
   - Evidence: Trajectory R19, Step 2 (reward 1).  

6. **Check F (Onsite Staff Credentials)**  
   - Inapplicable when onsite_service is false.  
   - Evidence: Trajectory R19, Step 1 (reward 0).  

## Verification
Confirm applicable checks with findings and evidence IDs. Use `approve` if all required checks pass.

## Constraints / Guardrails
- Always apply Check A unconditionally.
- Other checks depend on specific attribute values.
- Continue inspecting all checks even if defects are found.

## Output
Report with applicable checks, findings, and evidence IDs for decision making.
