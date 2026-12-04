---
name: dependency-w04-r13
description: |
  Shaped Joint Production Prerequisites with Core Delegation
---

### Shaped Joint Production Prerequisites

**Supported Rules:**  
- To produce `output:shape_joint`, the `activate_joint` operation must be completed before `shape_joint` can be executed. This is inferred from the terminal failure at step 5, where `shape_joint` was attempted without its required prerequisites, leading to irreversible scrapping.  
- The `treat_core` and `form_core` outputs are provided by the `core-processing` skill and serve as foundational prerequisites for downstream operations.  

**Applicability:**  
- The `shape_joint` tool requires `output:activate_joint` as a prerequisite, which is independent of core-processing but depends on the workpiece state post-core-processing.  
- Other operations (e.g., `tune_unit`, `calibrate_bench`) are contextually independent but may be required for unrelated product variants.  

**Unresolved Cases:**  
- The exact input dependencies for `shape_joint` are not explicitly documented in the tool descriptions. While `activate_joint` is a logical prerequisite (as its output is named `output:activate_joint`), this assumption is inferred from the failure, not from explicit rules.  
- Alternative explanations for the failure include missing inputs unrelated to `activate_joint` (e.g., calibration states or resource constraints), though these are not ruled out by the evidence.  

**Observations:**  
- The trajectory confirms that `shape_joint` cannot be executed without its prerequisites, but the specific missing input(s) remain unverified.  
- The `inspect` tool could clarify dependencies by revealing required inputs for `shape_joint` if invoked before execution.  

**Preserved Alternatives:**  
- If `activate_joint` is not the missing prerequisite, another untested operation (e.g., `assemble_unit`) might be required. The evidence does not exclude this possibility.

## Workflow
1. [reuse skill: core-processing | when: foundational core outputs required | provides: `output:form_core`, `output:treat_core`]
2. Execute `activate_joint` to produce `output:activate_joint` (prerequisite for `shape_joint`)

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:form_core` or `output:treat_core`

## Verification
- Confirm `output:form_core` and `output:treat_core` are present from the `core-processing` skill
- Ensure `output:activate_joint` is successfully generated before attempting `shape_joint`
- Verify no repeated processing attempts (would scrap workpiece)

## Constraints / Guardrails
- Repeating `core-processing` operations after success will permanently scrap the workpiece
- `core-processing` must be completed before executing `activate_joint`
- Cannot use `output:form_core` or `output:treat_core` as standalone product outputs; only as prerequisites

## Output
- `output:activate_joint` (required for `shape_joint`)
