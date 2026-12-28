---
name: multi-select-pr08-r09
description: |
  Skill: Determining Applicability of Supplier Checks Based on Public Attributes
---

# Determining Applicability of Supplier Checks Based on Public Attributes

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
1. [reuse skill: check-applicability-rules | when: evaluating check applicability | provides: determines which checks (A–F) apply based on public attributes]
2. Apply checks based on the output of the reuse reference
3. Check A (Entity identity): Always required
4. Check B (Account ownership): Always required
5. Check C (Direct settlement documents): Required if settlement_channel = "direct"
6. Check D (Platform payment authorization): Required if settlement_channel = "platform"
7. Check E (Data processing terms): Required if data_access = "personal"
8. Check F (Onsite staff credentials): Required if onsite_service = "true"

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
