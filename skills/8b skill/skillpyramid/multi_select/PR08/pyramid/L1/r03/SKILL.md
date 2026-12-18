---
name: supplier-mandatory-checks
description: |
  Higher-level skill for conditional checks with mandatory A/B verification
---

# Supplier Application Review with Conditional Checks

## Purpose
Provides a reusable capability to handle conditional checks while relying on mandatory entity identity (A) and account ownership (B) verification from a lower-level skill.

## When to Use
- When reviewing supplier applications with conditional check requirements
- After completing mandatory checks A and B using the lower-level skill

## Inputs / Expected Context
- Application ID
- Settlement_region, settlement_channel, data_access, onsite_service, supplier_tier attributes
- Evidence from mandatory checks A and B

## Workflow
1. **Mandatory Checks**:  
   [reuse skill: always-required-checks-a-b | when: verifying entity identity and ownership | provides: foundational identity verification]  
   - Execute checks A and B through the lower-level skill  
   - Record findings and evidence IDs from successful inspections  

2. **Conditional Checks**:  
   - **Check C (Direct Settlement Documents)**  
     - Required if `settlement_channel` is "direct"  
     - Inspect using `inspect(application_id, "C")` when condition is met  
   - **Check D (Platform Payment Authorization)**  
     - Required if `settlement_channel` is "platform"  
     - Inspect using `inspect(application_id, "D")` when condition is met  
   - **Check E (Data Processing Terms)**  
     - Required if `data_access` is "anonymous" or "personal"  
     - Inspect using `inspect(application_id, "E")` when condition is met  
   - **Check F (Onsite Staff Credentials)**  
     - Required if `onsite_service` is true  
     - Inspect using `inspect(application_id, "F")` when condition is met  

3. **Submit Report**:  
   - Include findings for all applicable checks with evidence IDs  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`  

## Verification
- Confirm mandatory checks A and B are inspected and have valid findings  
- Ensure conditional checks are inspected based on their respective attributes  
- Validate that no attribute dependencies override the mandatory checks  

## Constraints / Guardrails
- **Mandatory Dependency**: A and B must always be inspected first  
- **Conditional Logic**: Other checks depend on specific attribute values  
- **No Attribute Conflicts**: No attribute overrides the requirement for A and B  

## Output
- Findings for all applicable checks with evidence IDs from successful inspections  
- Decision: `approve` or `request_changes` based on findings
