---
name: multi-select-pr08-r12
description: |
  Provisional Skill: Applicability Rules for Supplier Checks
---

# Provisional Skill: Applicability Rules for Supplier Checks  
Based on the observed trajectory (ID: R12, step 4), the following rules are inferred for check applicability, grounded in the public attributes and inspection outcomes:  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was successfully inspected (reward: 1) with no attribute-specific conditions tied to the application’s attributes (supplier_tier: premium, settlement_region: overseas).  
- **Unresolved**: No evidence directly links this check to any of the five attributes. The policy states checks depend on at most two attributes, but this check’s applicability is not tied to any observed attribute in this case.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
- **Evidence**: The check was applied (reward: 1) because the application’s **settlement_channel** is "direct". The facts confirmed validity of the document (certificate number, issuer verification, and validity).  
- **Unresolved**: If **settlement_channel** were "platform", this check might not apply.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access is "anonymous"**.  
- **Evidence**: The check was applied (reward: 1) because the application’s **data_access** is "anonymous". The facts confirmed presence of purpose limitations, access controls, and deletion terms.  
- **Unresolved**: If **data_access** were "personal", this check might not apply.  

---

### Distinguished Possibilities  
- **Tested**:  
  - Check **C** applies when **settlement_channel is "direct"** (observed in this case).  
  - Check **E** applies when **data_access is "anonymous"** (observed in this case).  
- **Untested**:  
  - Check **A** may or may not depend on **supplier_tier** (premium in this case), but no evidence confirms this.  
  - If **settlement_region** were "domestic", Check **C** might not apply (but this is untested).  

---

### Reporting Procedure  
For a new application:  
1. **Check A**: Always include.  
2. **Check C**: Include if **settlement_channel is "direct"**.  
3. **Check E**: Include if **data_access is "anonymous"**.  
4. Submit findings and evidence IDs from successful inspections. Use **"approve"** if all checks are consistent; use **"request_changes"** if any check is defective.  

**Note**: This skill is based on the provided trajectory. Other cases may differ, and unresolved conditions (e.g., Check A’s dependency) require further evidence.

# Check Applicability Rules

## Purpose
Identifies which supplier review checks (A–F) apply based on five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier.

## When to Use
- When evaluating supplier applications for review checks
- When determining which checks to inspect based on attribute values
- When needing a standardized way to apply check applicability rules

## Inputs / Expected Context
- settlement_region (domestic/overseas)
- settlement_channel (direct/platform)
- data_access (none/anonymous/personal)
- onsite_service (true/false)
- supplier_tier (standard/premium)

## Workflow
[reuse skill: check-applicability-rules | when: evaluating supplier applications | provides: determination of applicable checks based on public attributes]

## Verification
- Confirm checks are applied based on attribute values
- Validate that no check is applied when its condition is not met
- Ensure checks are only applied when their respective attributes are satisfied

## Constraints / Guardrails
- Each check depends on at most two public attributes
- Always apply checks A and B regardless of attributes
- Check C and D are mutually exclusive based on settlement_channel
- Check E applies only when data_access is not "none"
- Check F applies only when onsite_service is "true"

## Output
- Array of applicable checks (A–F) based on attribute values
- Finding and evidence IDs for each applicable check
- Decision: approve or request_changes based on findings
