---
name: multi-select-pr11-r20
description: |
  Supplier Application Review Rules with Attribute-Based Applicability Checks
---

## Purpose
Determine which checks (A-F) are applicable for supplier applications by delegating applicability evaluation to a shared skill, then execute inspections and report generation.

## When to Use
- When reviewing supplier applications
- When attribute values (settlement_channel, data_access, onsite_service, etc.) are available

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID (A-F) to evaluate

## Workflow
[reuse skill: check-applicability-attribute-combinations | when: attribute values are available | provides: applicability determination]

1. **Attribute-Based Applicability Check**:  
   Use the shared skill to determine which checks (A-F) are applicable based on attribute combinations.  
   - For each check, evaluate against fixed rules (e.g., `settlement_channel == "direct"` for Check C).  
   - Record reward status (1/0) for each check.  

2. **Inspection Execution**:  
   For each check with reward 1:  
   - Call `inspect(application_id, check_id)` with evidence from historical records  
   - Collect findings and evidence IDs from successful inspections  

3. **Report Generation**:  
   - Submit report with applicable checks, findings, and evidence IDs  
   - Use `approve` if all findings are consistent  
   - Use `request_changes` if any findings are defective  

## Verification
- Confirm applicability rules delegate to the shared skill  
- Validate that only applicable checks (with reward 1) are included in the report  
- Ensure evidence IDs correspond to successful inspections  

## Constraints / Guardrails
- Relies on fixed applicability rules from `check-applicability-attribute-combinations`  
- No attribute dependencies beyond those explicitly documented  
- Requires valid historical records for inspection evidence  

## Output
- Report with applicable check IDs, findings, and evidence IDs  
- Decision: `approve` or `request_changes`
