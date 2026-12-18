---
name: supplier-check-applicability-schema
description: |
  Abstract schema for evaluating check applicability based on attribute combinations
---

# Supplier Application Check Applicability Schema

## Purpose
Define a standardized framework for determining which checks (A-F) apply to a supplier application based on attribute combinations.

## When to Use
When evaluating a supplier application, use this schema to determine which checks are required based on the following attributes:
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)
- settlement_region (domestic/overseas)

## Inputs / Expected Context
- Application attributes (settlement_channel, data_access, onsite_service, supplier_tier, settlement_region)
- Check applicability rules defined as Boolean functions of up to two attributes

## Workflow
1. **Entity Verification**  
   [reuse skill: always-required-checks | when: entity verification | provides: mandatory checks A and B]  
   - Validate entity identity (Check A) and account ownership (Check B) using the always-required-checks skill

2. **Check Evaluation**  
   For remaining checks (C-F), determine applicability by evaluating conditions:  
   - Check C: Required if settlement_channel == "direct"  
   - Check D: Required if settlement_channel == "platform"  
   - Check E: Required if data_access == "personal" or "anonymous"  
   - Check F: Required if onsite_service == "true"  

3. **Dependency Handling**  
   Resolve any dependencies on unresolved attributes (e.g., supplier_tier) through inspection  

4. **Report Submission**  
   Include all applicable checks with findings and evidence IDs. Use `approve` if all checks pass, otherwise `request_changes`

## Verification
- Confirm entity verification delegates to always-required-checks skill  
- Ensure remaining checks depend on at most two attributes  
- Validate checks are independent of IDs, material quality, and inspection order  

## Constraints / Guardrails
- **Fixed Policy**: Applicability rules remain consistent across applications  
- **Attribute Limit**: Each check depends on at most two attributes  
- **Order-Independent**: Entity verification can occur at any stage  
- **Unresolved Cases**: Continue inspecting until sufficient evidence is gathered for conditional checks  

## Output
- List of applicable checks with findings and evidence IDs  
- Decision: `approve` if all checks pass, `request_changes` if any findings are defective
