---
name: supplier-checks-applicability
description: |
  Determines applicable checks for supplier applications using reusable mandatory checks and attribute-based conditions
---

# Supplier Application Check Applicability Rules

## Purpose
Evaluates which checks are required for a supplier application based on attributes like tier, settlement method, and service type. Delegates mandatory checks (A and B) to a reusable atomic skill.

## When to Use
- When assessing check requirements for new applications
- When attributes indicate specific check dependencies (e.g., premium tiers, platform settlements)
- After verifying mandatory checks (A and B) via the shared skill

## Inputs / Expected Context
- Application ID
- supplier_tier (standard/premium)
- settlement_channel (direct/platform)
- onsite_service (true/false)
- data_access (none/anonymous/personal)

## Workflow
1. **Delegate Mandatory Checks**  
   [reuse skill: always-required-checks-a-b | when: always | provides: entity identity and account ownership verification]  
   - Inspect Check A and B using the shared skill  
   - Record findings and evidence IDs for both checks  

2. **Evaluate Conditional Checks**  
   - **Check D (Platform payment authorization)**  
     - Applicable if `settlement_channel == "platform"`  
     - Use `inspect(application_id, "D")` to verify authorizing entity and signature  
   - **Check C (Direct settlement documents)**  
     - Inapplicable if `settlement_channel == "platform"`  
     - Skip inspection for platform channels (confirmed inapplicability in R14)  
   - **Check F (Onsite staff credentials)**  
     - Inapplicable if `onsite_service == false`  
     - Skip inspection for off-site services (confirmed inapplicability in R14)  
   - **Check E (Data processing terms)**  
     - Applicable if `data_access == "personal"`  
     - Inspect only when personal data access is indicated  

3. **Submit Report**  
   - Include findings for all applicable checks (A, B, and conditionally C/D/E/F)  
   - Use `request_changes` if any findings are defective (e.g., missing documents)  
   - Final decision: `approve` if all required checks pass  

## Verification
- Confirm mandatory checks (A and B) are always inspected and reported  
- Validate conditional checks are applied based on attribute values  
- Ensure no attribute overrides the mandatory nature of A and B  

## Constraints / Guardrails
- **Mandatory Checks**: A and B must always be inspected, regardless of other attributes  
- **Conditional Checks**: C, D, E, F depend on specific attribute values (see rules)  
- **No Attribute Dependencies**: A and B are not influenced by settlement_region or other factors  

## Output
- Findings for Check A and B from the shared skill  
- Findings for conditionally applicable checks (C/D/E/F) with evidence IDs  
- Decision: `approve` or `request_changes` based on all findings
