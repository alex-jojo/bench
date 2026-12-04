---
name: dependency-w06-r01
description: |
  Provisional Skill: Direct Core Treatment for Treated Core Output
---

### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rule**:  
To produce the `output:treat_core`, the `treat_core` tool can be applied directly when the starting stock already includes the necessary prerequisites (e.g., a formed or untreated core). This trajectory confirms that no prior operations (e.g., `form_core`, `calibrate_bench`) were required for this specific instance.

**Applicability**:  
- **Observed Success**: The `treat_core` operation succeeded immediately, producing the required output without prior steps.  
- **Resource Context**: Starting stock had no listed processing, but the workpiece was still valid for `treat_core`, implying the core was pre-formed or the tool accepts raw stock.  

**Unresolved Cases**:  
- **Untested Dependencies**: Whether `form_core` or other tools are required in other scenarios (e.g., if the starting stock lacks a pre-formed core).  
- **Alternative Explanations**: The success might depend on implicit prerequisites not logged in `starting_stock` (e.g., a calibrated fixture or shaped joint).  

**Evidence-Driven Boundaries**:  
- **Confirmed**: `treat_core` alone suffices for this target when inputs are met.  
- **Ruled Out**: No failure occurred from skipping `form_core` or `calibrate_bench` here, but this does not generalize to all cases.  

**Future Guidance**:  
Test whether `treat_core` requires `form_core` as a prerequisite in new scenarios. Reuse this direct treatment path when starting stock includes a valid core input.
