---
name: dependency-w02-r06
description: |
  Calibrate Fixture for Direct Output with Prerequisite Validation
---

# Calibrate Fixture for Direct Output with Prerequisite Validation

## Purpose
Ensure safe execution of the calibrate_bench tool by validating prerequisites before direct calibration on initial stock, preventing irreversible workpiece failure.

## When to Use
When executing calibrate_bench directly on initial stock with no prior processing required (as indicated by starting_stock having no listed operations), after confirming no dependencies exist through prerequisite validation.

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Confirmation that no prior operations are required (via validate-prerequisites)
- Remaining work units (must be ≥1 for processing)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. If validation confirms no required inputs for calibrate_bench:
   - Execute calibrate_bench directly on initial stock
   - Consume 1 work unit and 1 call
3. Confirm output:calibrate_bench via inspection
4. Call finish_work_order after verification

## Verification
Confirm that:
- validate-prerequisites confirms no missing inputs
- calibrate_bench execution immediately produces output:calibrate_bench
- Inspection validates output availability without prior processing steps

## Constraints / Guardrails
- Cannot be used if prior operations are required (validation would fail)
- Must be executed before calibrate_bench to prevent workpiece scrapping
- Repeating validation after failed operations will not recover the workpiece

## Output
Calibrated fixture output (`output:calibrate_bench`) confirmed through direct execution after prerequisite validation
