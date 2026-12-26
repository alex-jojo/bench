---
name: dependency-w01-r14
description: |
  Provisional skill: Complete a local assembly order from treated-core stock
---

# Provisional skill: Complete a local assembly order from treated-core stock

Reuse `output:treat_core` as supplied; it does not imply `output:form_core` is present. Run only missing operations whose inputs are available, then submit the local assembly output with `finish_work_order`. Never repeat processing or probe an uncertain prerequisite by running the station: an invalid attempt scraps the workpiece.

- **Activation can come first.** Step 1 produced `output:activate_joint` with only the treated core available. Shaping, calibration, and forming were not prerequisites for activation in this run. Whether activation needs the treated core was not tested.
- **Forming was legal; calibration was unnecessary.** Steps 2–3 successfully calibrated and then formed the core. Only activation and forming counted toward the required outputs. The terminal report gives four required new outputs and a five-call minimum including submission, leaving no room for calibration on the optimal route. The run does not establish whether forming needs activation or the treated core.
- **Do not assemble from the step-3 stock.** Step 4 scrapped the workpiece for a missing prerequisite despite activation, calibration, formed core, and treated core being present. The four-output count points to activation, forming, assembly, and one additional output. The trace does not identify that output: shaping, tuning, and packaging were all absent. Their names alone do not establish which is needed or when it can run.

This evidence is for the local assembly target with treated-core stock. No product or delivery acceptance rule was tested.
