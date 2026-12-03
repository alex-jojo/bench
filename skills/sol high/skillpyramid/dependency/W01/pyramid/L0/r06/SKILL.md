---
name: dependency-w01-r06
description: |
  Calibrated fixture: reuse stock and submit the local output
---

## Calibrated fixture: reuse stock and submit the local output

For a local order requiring `output:calibrate_bench`, reuse it if it is in `starting_stock`. Otherwise, with the recorded starting conditions and a work unit available, run `calibrate_bench` once, then submit with `finish_work_order`. Skip inspection when stock and processing feedback already establish the needed state. That is two calls from empty listed stock, or one if the output is supplied.

**Evidence:** Step 1 found no listed outputs. Step 2 produced `output:calibrate_bench` for one work unit. Step 3 confirmed calibration was the only completed operation, and step 4 accepted the local order. The run succeeded in four calls; the reported minimum was two. Both inspections were redundant in this case.

**Limits:** This rules out any other listed processing output being required before calibration or for this local acceptance under the recorded conditions. It does not establish dependencies among the other stations or product and delivery acceptance rules. Calibration could be a prerequisite, an acceptance requirement, both, or neither for those untested goals.
