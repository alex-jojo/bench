# Complete a workpiece from supplied stock

Read `required_output`, `starting_stock` and `submission_tool`. Each processing tool adds `output:<tool name>`. Work backwards from the target below, stopping at every supplied or completed output. Run each missing tool once after its inputs are ready. Count one call and one work unit per applied operation, then reserve one call for submission.

| Processing tool | Inputs to have ready | Observed steps |
|---|---|---|
| `treat_core`, `activate_joint`, `calibrate_bench` | Each can start independently on bare stock. | R01, R03 and R06 each inspect an empty inventory at step 1 and complete the corresponding operation at step 2. |
| `form_core` | `treat_core` | R02 step 2 succeeds with only treatment supplied. R11 step 4 voids the workpiece when treatment is missing. |
| `shape_joint` | `activate_joint` | R04 step 2 succeeds with only activation supplied. R12 step 4 voids the workpiece without activation. |
| `assemble_unit` | Both `form_core` and `shape_joint` | R05 step 4 succeeds before calibration. R13 step 5 lacks the formed core. R14 step 4 lacks the shaped joint. Both attempts void the workpiece. |
| `tune_unit` | Both `assemble_unit` and `calibrate_bench` | R09 completes assembly before calibration and R10 reverses them. Both tune successfully. R15 step 6 lacks assembly and R16 step 4 lacks calibration. Both void. |
| `package_unit` | `tune_unit` | R08 steps 4–5 tune then package. R17 step 5 voids with assembly and calibration ready but tuning missing. |

For a local `output:...` order, finish as soon as that output is ready. For `product-luma`, finish with assembly ready (R05 steps 4–5 accepted, R18 step 5 rejected before assembly). For `product-nova`, finish with tuning ready (R07 steps 4–5 accepted, R19 step 6 rejected after assembly and calibration alone). Use `finish_work_order` for those targets. For `delivered`, package the tuned unit and use `deliver` (R08 steps 5–6 accepted, R20 step 7 rejected before packaging). These are sufficient inventories under the observed production rules. A redundant check for an upstream output is indistinguishable because completed outputs persist.

Use the latest `available_outputs` to update the plan. `inspect` costs a call and its `episode_completed_operations` excludes supplier work (R02 step 1). Repeating an operation or missing a prerequisite permanently scraps the workpiece. At zero work units, processing makes no progress. Submission ends the order even on rejection.
