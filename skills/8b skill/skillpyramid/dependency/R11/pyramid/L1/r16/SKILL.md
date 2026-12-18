---
name: dependency-r11-r16
description: |
  Ensure `map_lines` prerequisite `account_index` is fulfilled through reusable group expansion.
---

# Dependency R11-R16: Map Lines Prerequisite Enforcement

## Purpose
Guarantee the `account_index` prerequisite for `map_lines` is fulfilled by leveraging reusable group expansion capabilities, preventing candidate voiding due to missing dependencies.

## When to Use
When executing `map_lines` requires an `account_index` that must be explicitly generated through group expansion, ensuring prerequisite satisfaction before mapping operations.

## Inputs / Expected Context
- A worksheet containing the supplier's batch and available outputs.
- A deliverable requiring `map_lines` execution, which depends on `account_index`.
- No pre-existing `account_index` in the worksheet, necessitating its creation.

## Workflow
1. **Reuse Group Expansion**: [reuse skill: direct-group-expansion | when: period expansion needed | provides: period_expanded]  
   - Expand the period group using the shared `direct-group-expansion` skill to ensure proper group handling.
2. **Load Dictionary**: Attach the account dictionary to the workbook using `load_dictionary` to establish mapping context.
3. **Map Lines**: Execute `map_lines` after confirming `account_index` is available, ensuring prerequisite fulfillment.

## Verification
- Confirm `account_index` exists in the worksheet before attempting `map_lines`.
- Validate that `direct-group-expansion` was invoked for period expansion, ensuring no manual expansion steps are duplicated.

## Constraints / Guardrails
- **Mandatory Prerequisite**: Assumes `account_index` must be explicitly generated; does not handle cases where it is optional.
- **Group-Specific Expansion**: Only applies to period expansion; other group types require separate expansion steps.
- **No Overlap**: Does not handle concurrent group expansions or complex dependency chains beyond single-group prerequisites.

## Output
A worksheet with `account_index` fulfilled through period expansion and dictionary attachment, enabling successful `map_lines` execution without candidate voiding.
