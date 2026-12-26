---
name: dependency-fp02-r15
description: |
  Provisional Skill: **Necessity of `build_floor_slabs` for Deliverable Completion**
---

### Provisional Skill: **Necessity of `build_floor_slabs` for Deliverable Completion**

#### **Established Observations**  
The trajectory **R15** fails during publication because the required output `floor_slabs` is absent from the final inventory. The sequence of actions (extruding walls, resolving door positions, cutting openings) generates intermediate artifacts like `wall_solids`, `door_positions`, and `walls_with_openings`, but none of these tools or outputs directly produce `floor_slabs`. The `build_floor_slabs` tool, which explicitly creates `floor_slabs`, is never invoked in this trajectory.  

#### **Ruled Out Possibility**  
The evidence rules out the possibility that intermediate steps (e.g., `extrude_walls`, `cut_openings`) could indirectly satisfy the deliverable requirement for `floor_slabs`. The tool `build_floor_slabs` is the sole producer of `floor_slabs` in the available toolset, and its absence in the trajectory directly correlates with the publication rejection.  

#### **Untested Possibility**  
An untested possibility is whether alternative workflows (e.g., combining `stitch_sheets` or `calibrate_mosaic` with untried tools) might generate `floor_slabs` through indirect means. However, the tools listed do not support such derivations, and the trajectory’s failure confirms that `build_floor_slabs` is explicitly required.  

#### **Applicability and Constraints**  
This skill applies to instances where `floor_slabs` is a required output and the tool `build_floor_slabs` is available. It does **not** establish an "always" rule, as other instances might have different toolsets or workflows. Alternative explanations (e.g., missing starting_stock) are preserved but not tested in this case.  

#### **Citation**  
Trajectory **R15** (FP02) demonstrates that omitting `build_floor_slabs` leads to publication rejection, confirming its necessity.
