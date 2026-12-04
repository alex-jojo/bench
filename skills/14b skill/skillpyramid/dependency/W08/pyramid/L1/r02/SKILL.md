---
name: dependency-w08-r02
description: |
  Provisional Skill: Form Core Output Directly with Calibration Delegation
---

### Provisional Skill: Form Core Output Directly with Calibration Delegation  
**Supported Rule:**  
When the target is to produce `output:form_core` and the starting stock includes `output:treat_core` (but not `output:form_core`), executing `form_core` directly achieves the goal without requiring prior steps. Calibration (`calibrate_bench`) is explicitly delegated as a prerequisite when required by the workflow.  

**Applicability:**  
- The trajectory confirms that `form_core` can be run immediately after inspection, producing the required output.  
- The presence of `output:treat_core` in starting stock does not block or require interaction with `form_core` in this case.  
- Calibration (`calibrate_bench`) is a prerequisite in some configurations, and this skill now delegates to it explicitly when needed.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `form_core` might require additional prerequisites (e.g., `output:treat_core` as input) in other scenarios.  
- **Ruled Out:** The need to calibrate fixtures (`calibrate_bench`) or assemble units (`assemble_unit`) to achieve `output:form_core` in this specific case.  

## When to Use
When the target is to produce `output:form_core` and the starting stock includes `output:treat_core`, or when calibration is required as a prerequisite for `form_core`.

## Workflow
1. [reuse skill: calibrate-bench | when: calibration is required | provides: calibrated fixture output]
2. Run the `form_core` tool directly if no prior calibration is needed.
3. Confirm the output `output:form_core` is generated via inspection.

## Verification
- The `inspect` tool confirms `output:form_core` is available in `available_outputs`.
- If calibration was required, `output:calibrate_bench` must be present in `available_outputs` before `form_core` execution.
- No errors or missing prerequisites are reported during calibration or core formation.

## Constraints / Guardrails
- Repeating `calibrate_bench` after completion will scrap the workpiece.
- Calibration must be completed before any dependent operations (e.g., `form_core`, `tune_unit`) if required.
- `form_core` execution assumes `output:treat_core` is present in starting stock unless explicitly overridden by calibration dependencies.

## Output
- `output:form_core` (the formed core output) or `output:calibrate_bench` if calibration was required.
