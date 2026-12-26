---
name: dependency-w06-r06
description: |
  Provisional Skill: **Product-Vela Acceptance via Joint Shaping and Bench Calibration**
---

### Provisional Skill: **Product-Vela Acceptance via Joint Shaping and Bench Calibration**

#### **Established Conditions**  
- The presence of `output:activate_joint` (preloaded in starting_stock), `output:shape_joint`, and `output:calibrate_bench` suffices to meet the acceptance rule for `product-vela` in this instance.  
- Submission via `finish_work_order` is valid when these three outputs are available, as evidenced by the successful terminal outcome.  

#### **Untested Possibilities**  
- Whether additional outputs (e.g., `output:treat_core`, `output:form_core`, or `output:package_unit`) are required for `product-vela` acceptance in other scenarios remains untested. This trajectory did not require them, but their exclusion cannot be definitively ruled out.  

#### **Evidence-Ruled-Out Cases**  
- Repeating operations (e.g., re-running `shape_joint` or `calibrate_bench`) is invalid, as the trajectory ended without such attempts. However, this does not confirm that such actions are universally disallowed—only that they were unnecessary here.  

#### **Constraints**  
- `output:activate_joint` must be preloaded; no steps in this trajectory generated it.  
- `shape_joint` and `calibrate_bench` are independently required and may be reordered (e.g., calibrate first, then shape).  
- Submission via `finish_work_order` is only valid after all acceptance-rule outputs are present.  

#### **Alternative Explanations**  
- The acceptance rule for `product-vela` might implicitly require `output:assemble_unit` or `output:tune_unit`, but their absence in this case does not confirm or deny this. Further trajectories would be needed to resolve this ambiguity.  

**Note:** This skill applies only to the observed conditions in this instance. Generalization beyond this case requires additional evidence.

## Inputs / Expected Context
- Starting stock with `output:activate_joint` preloaded
- [reuse skill: form-core-output | when: required | provides: output:form_core]
- Sufficient work units for `shape_joint` and `calibrate_bench` operations

## Constraints / Guardrails
- `output:activate_joint` must be preloaded; no steps in this trajectory generated it.
- `shape_joint` and `calibrate_bench` are independently required and may be reordered (e.g., calibrate first, then shape).
- Submission via `finish_work_order` is only valid after all acceptance-rule outputs are present.
