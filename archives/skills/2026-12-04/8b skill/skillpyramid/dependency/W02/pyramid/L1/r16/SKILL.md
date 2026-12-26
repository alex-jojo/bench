---
name: dependency-w02-r16
description: |
  Produces tune_unit output using sequential prerequisite validation
---

### Dependency-W02-R16: Tuning-Station Output Production  
**Supported Rules**:  
- To produce `output:tune_unit`, the following prerequisites must be validated:  
  - `output:form_core` (core-forming station)  
  - `output:shape_joint` (joint-shaping station)  
  - `output:calibrate_bench` (fixture calibration)  

**Applicability**:  
- Valid for work orders targeting `output:tune_unit` where starting stock includes `output:treat_core` and `output:activate_joint`  
- Requires the absence of conflicting operations  

**Unresolved Cases**:  
- Could `output:assemble_unit` or `output:package_unit` be required? Evidence does not confirm  

**Observations**:  
- Failure occurs with missing prerequisites despite completing required outputs  
- Starting stock includes `output:treat_core` and `output:activate_joint` (not used in this context)  

**Alternative Explanations**:  
- Unobserved dependencies or hidden rules may affect execution  

## Purpose
Produces `output:tune_unit` through validated sequential processing with explicit dependencies  

## When to Use
For workflows requiring tuning station output after core-forming, joint-shaping, and calibration  

## Inputs / Expected Context
- `output:form_core`, `output:shape_joint`, `output:calibrate_bench`  
- `tune_unit` tool availability  
- Starting stock containing `output:treat_core` and `output:activate_joint`  

## Workflow
1. [reuse skill: sequential-prerequisite-validation | when: validate prerequisites | provides: dependency enforcement]  
2. Execute `tune_unit` tool with required inputs  
3. Verify `output:tune_unit` availability through inspection  

## Verification
- Confirm `output:tune_unit` appears in available_outputs  
- Ensure prerequisites are validated before execution  
- Validate no missing_processing_prerequisite errors  

## Constraints / Guardrails
- **Strict Order Enforcement**: Prerequisites must be validated before execution  
- **No Parallel Execution**: Dependent operations must execute sequentially  
- **Dynamic Dependencies**: Acceptance rules may require additional outputs  

## Output
`output:tune_unit` produced through validated sequential processing
