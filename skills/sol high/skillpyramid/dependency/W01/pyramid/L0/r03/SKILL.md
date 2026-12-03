---
name: dependency-w01-r03
description: |
  Provisional skill: Activate a joint for a local order
---

## Provisional skill: Activate a joint for a local order

For a local order requiring only `output:activate_joint`, reuse it if it is already available. Otherwise, on the supplied base stock, call `activate_joint` and then `finish_work_order`. Skip inspection when starting stock and processing feedback already establish what is available.

**Evidence:** Step 1 found no available outputs or completed operations. `activate_joint` succeeded at step 2, and step 3 confirmed it was the only completed operation and its output was the only one available. `finish_work_order` accepted the result at step 4. The run spent one work unit and used four calls; the reported minimum was two. The two inspections added calls without advancing the workpiece.

**Scope:** This rules out `output:shape_joint` or any other listed processing output being a prerequisite for activation on the recorded stock. It does not establish what shaping requires, whether shaping is downstream of activation or independent, or which outputs product and delivery orders require. Plan those orders from their own acceptance rules rather than treating activation alone as sufficient.
