

## Mandatory Requirements
- **Check A** is always applicable
- **Check B** applies if applicant_entity_id matches account_owner_entity_id
- **Checks C, D, E, F** are conditionally required based on attributes

## Applicability Conditions
| Check | Applicability Conditions |
|-------|-------------------------|
| A | Always applicable |
| B | applicant_entity_id == account_owner_entity_id |
| C | settlement_channel == 'direct' |
| D | settlement_channel == 'platform' |
| E | data_access != 'none' (i.e., 'anonymous' or 'personal') |
| F | supplier_tier == 'premium' AND onsite_service == true |

## Decision Logic
- If any applicable check has finding='defective', decision must be request_changes
- If all applicable checks have finding='consistent', decision must be approve

## Inspection Rules
- inspect() requires check_id matching policy conditions
- submit_report() requires all applicable checks inspected
- material_handles are consumed per inspection call

## State Transitions
- When settlement_channel='direct', Check C becomes applicable
- When settlement_channel='platform', Check D becomes applicable
- When data_access!='none', Check E becomes applicable
- When supplier_tier='premium' AND onsite_service=true, Check F becomes applicable
- Check A is always active

Dependencies: Check A requires material handle M1. Check B requires M2. Check C requires M3. Check D requires M4. Check E requires M5. Check F requires M6.

Ordered inspections: Always inspect A. Inspect B if entity ID match. Inspect C/D based on settlement_channel. Inspect E if data_access is personal. Inspect F if supplier_tier='premium' AND onsite_service=true.
