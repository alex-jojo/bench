---
name: dependency-w12-r14
description: |
  Calibrate Bench with Direct Tool Application
---

### Calibrate Bench with Direct Tool Application

## Purpose
Calibrate the bench using a direct tool application when prerequisites are met, ensuring proper workflow execution.

## When to Use
- Calibration requires **treated_core** and **formed_core** inputs
- No conflicting processing rules or prerequisites are observed
- Direct tool application is applicable when inputs are available

## Inputs / Expected Context
- **treated_core** (from `treat_core`)
- **formed_core** (from `form_core`)
- No prior processing operations listed in starting_stock
- Available outputs include `output:treat_core` and `output:form_core`

## Workflow
1. Verify **treated_core** and **formed_core** are present in available_outputs
2. [reuse skill: direct-tool-application | when: inputs available | provides: direct tool execution]
3. Confirm the `calibrate_bench` output is produced
4. Submit the completed calibration via `finish_work_order` as appropriate

## Verification
- Confirm `output:calibrate_bench` is present in available_outputs
- Validate submission success via inspection
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when both **treated_core** and **formed_core** are available
- Cannot handle workflows requiring intermediate steps (e.g., core-forming)
- Does not account for hidden dependencies not detected in starting_stock

## Output
- Calibration output from `calibrate_bench`
- Submission confirmation via `finish_work_order`
