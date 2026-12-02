---
name: supplier-application-check-applicability-framework
description: |
  Abstract framework for determining check applicability based on attribute pairs in supplier applications
---

# Supplier Application Check Applicability Framework

## Purpose
Determine which checks are required for a supplier application by evaluating attribute pairs, following a fixed policy of Boolean functions based on up to two attributes per check.

## When to Use
When reviewing a supplier application, use this framework to:
1. Evaluate the five public attributes: settlement_region (domestic/overseas), settlement_channel (direct/platform), data_access (none/anonymous/personal), onsite_service (true/false), supplier_tier (standard/premium)
2. Select applicable checks based on attribute pairs
3. Execute inspections and generate a final decision

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Historical records of previous applications
- Inspection tool (inspect) and submission tool (submit_report)

## Workflow
1. **Attribute Evaluation**: 
   - Analyze the five public attributes to identify potential attribute pairs that may trigger specific checks
   - Each check is defined by a Boolean function of up to two attributes

2. **Check Selection**:
   - Apply checks based on attribute pairs:
     - Check F (Onsite Staff Credentials) → onsite_service == true
     - Check B (Account Ownership) → supplier_tier == premium
     - Check E (Data Processing Terms) → data_access == personal
     - Check C (Direct Settlement Documents) → settlement_channel == direct
     - Check D (Platform Payment Authorization) → settlement_channel == platform
     - Check A (Entity Identity) → always required

3. **Inspection Execution**:
   - For each applicable check, perform `inspect(application_id, check_id)`
   - Collect findings and evidence IDs from successful inspections

4. **Report Submission**:
   - Use `submit_report` with all applicable checks, their findings, and evidence IDs
   - Decide `approve` if all findings are consistent; otherwise, `request_changes`

## Verification
- Confirm all applicable checks are included exactly once
- Ensure findings and evidence IDs match inspection results
- Validate decision logic (approve/request_changes) based on findings

## Constraints / Guardrails
- **Attribute Limit**: Each check depends on at most two attributes
- **Fixed Policy**: Rules are consistent across all applications
- **Defect Handling**: Continue inspecting all applicable checks even after finding defects
- **No Merging**: Maintain distinct check rules; this framework only abstracts the selection process

## Output
- Report object with:
  - checks: array of applicable checks with check_id, finding, evidence_id
  - decision: "approve" or "request_changes"
- Evidence IDs from successful inspections
- Final decision based on findings
