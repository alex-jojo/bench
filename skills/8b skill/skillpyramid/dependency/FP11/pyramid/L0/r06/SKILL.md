---
name: dependency-fp11-r06
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To deliver the required output `door_positions`, the step `resolve_door_positions` must be executed **after** `extract_wall_axes` and **before** `publish`. This is inferred from the trajectory where `extract_wall_axes` was completed (producing `wall_axes`), but `door_positions` was missing at publication.  

**Applicability**: This rule applies when the target deliverable is `door_positions` and the inventory includes `wall_axes` (or its prerequisites like `assembled_plan`).  

**Unresolved Case**: The trajectory did not include `calibrate_mosaic`, which could theoretically refine coordinate systems for door positioning. However, the evidence rules out its necessity here, as the task failed without it. Alternative explanations (e.g., calibration dependencies) remain possible but are not confirmed by this instance.  

**Citation**: Trajectory `R06` (FP11) observes the absence of `door_positions` at publication, confirming the missing step.
