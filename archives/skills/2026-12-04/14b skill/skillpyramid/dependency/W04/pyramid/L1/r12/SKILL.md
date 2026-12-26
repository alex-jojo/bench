---
name: dependency-w04-r12
description: |
  Provisional Skill: **Shaped Joint Prerequisite for Activation with Core Processing**
---

### Provisional Skill: **Shaped Joint Prerequisite for Activation with Core Processing**

**Established Rule:**  
The `activate_joint` tool requires the `output:shape_joint` as a prerequisite. This is inferred from the failure at step 4, where attempting `activate_joint` resulted in irreversible scrapping due to a missing processing prerequisite. At that point, available outputs included `output:calibrate_bench`, `output:tune_unit`, and `output:treat_core` (via [reuse skill: core-processing | when: core preparation | provides: foundational core outputs]), but **no `output:shape_joint`** was present. The trajectory confirms that `shape_joint` was never executed, establishing its necessity for `activate_joint`.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** The absence of `output:shape_joint` directly caused the failure. This rules out paths that skip `shape_joint` for `activate_joint` in this instance.  
- **Untested:** Whether other prerequisites (e.g., `output:form_core` or `output:assemble_unit`) might also be required for `activate_joint` remains unconfirmed. This single example does not establish exclusivity of the `shape_joint` dependency.

**Alternative Explanations Preserved:**  
While the evidence strongly implicates `shape_joint` as a missing prerequisite, the system’s implicit dependency rules are not fully specified. Other unobserved dependencies or interactions (e.g., `treat_core` affecting `activate_joint`) cannot be definitively ruled out without further testing.  

**Applicability:**  
This rule applies to tasks targeting `output:activate_joint` in this instance. Reuse of `output:shape_joint` (if available) is required before invoking `activate_joint`. Core-processing must be completed first to ensure foundational outputs are available for downstream operations.

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:shape_joint`
- [reuse skill: core-processing | when: core preparation | provides: foundational core outputs]

## Workflow
1. Execute `shape_joint` to produce `output:shape_joint`
2. Execute `activate_joint` to produce `output:activate_joint`

## Verification
- Confirm `output:shape_joint` is present in available_outputs
- Ensure no repeated processing attempts (would scrap workpiece)
- Verify core-processing outputs (`output:form_core`, `output:treat_core`) are available via reuse reference

## Constraints / Guardrails
- Repeating `shape_joint` after success will permanently scrap the workpiece
- `shape_joint` must be executed before `activate_joint`
- Core-processing must be completed prior to this skill's execution
- Cannot be used as standalone product outputs; only as prerequisites

## Output
- `output:shape_joint`
