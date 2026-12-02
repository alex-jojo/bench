---
name: multi-select-pr10-r12
description: |
  Supplier Application Review Rules with Check C Reuse
---

# Supplier Application Review Rules with Check C Reuse

## Purpose
Applies review rules for supplier applications, including direct settlement document verification when applicable.

## When to Use
- When reviewing supplier applications with settlement_channel, data_access, and supplier_tier attributes.

## Inputs / Expected Context
- `settlement_channel` attribute value
- `data_access` attribute value
- `supplier_tier` attribute value
- Application ID for inspection

## Workflow
1. **Always Inspect**:  
   - [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Direct settlement document verification]  
   - Inspect checks A (Entity identity) and B (Account ownership) regardless of attributes.  
   - Inspect check E (Data processing terms) if `data_access == "personal"`.  

2. **Conditional Inspections**:  
   - If `settlement_channel == "direct"`, trigger the shared skill for document verification.  
   - Use findings from all applicable checks to construct the report.  

3. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs.  
   - Use `approve` if no defective findings, otherwise `request_changes`.  

## Verification
- Confirm all required checks (A, B, C, E) are inspected based on attribute values.  
- Validate that findings from Check C are properly integrated into the report.  

## Constraints / Guardrails
- Only inspect Check C when `settlement_channel == "direct"`.  
- Always inspect checks A and B regardless of attributes.  
- Check E is conditional on `data_access == "personal"`.  

## Output
- Report with findings from applicable checks (A, B, C, E).  
- Decision: `approve` or `request_changes` based on findings.
