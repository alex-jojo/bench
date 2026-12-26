---
name: dependency-w12-r14
description: |
  Provisional Skill: **Fixture Calibration Requires Shaped Joints**
---

### Provisional Skill: **Fixture Calibration Requires Shaped Joints**

**Observations Establish:**  
- The trajectory attempted to calibrate the bench after activating a joint (`activate_joint`), but this failed due to a "missing_processing_prerequisite."  
- The available outputs at the time of calibration included `output:assemble_unit`, `output:form_core`, `output:treat_core`, and `output:activate_joint`, but calibration failed.  
- The starting stock included `output:treat_core`, and the steps included forming, assembling, and activating components.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** Activating the joint (`activate_joint`) alone does not satisfy the prerequisite for calibrating the bench. The failure confirms that `calibrate_bench` requires an unmet dependency not addressed by the current sequence.  
- **Untested:** Whether shaping the joint (`shape_joint`) first would satisfy the prerequisite (e.g., producing `output:shape_joint` before calibration). The evidence does not confirm or deny this alternative.  

**Applicability:**  
This skill applies to work orders targeting `output:calibrate_bench` when joint-related prerequisites are unmet. It highlights the need to prioritize shaping joints over activation in such cases.  

**Unresolved Cases:**  
- The exact input requirements for `calibrate_bench` remain unspecified in the tool description, leaving ambiguity about whether `shape_joint` or another step is required.  
- No evidence confirms whether `assemble_unit` or other outputs are sufficient for calibration.  

**Alternative Explanations Preserved:**  
- The failure could stem from missing inputs unrelated to joint shaping (e.g., insufficient treatment of the core or incomplete assembly).  
- The prerequisite might involve a combination of steps not tested here.
