---
name: dependency-cu04-cu04-r05
description: |
  Provisional Skill: Glyph Installation Dependency
---

### Provisional Skill: Glyph Installation Dependency

**Supported Rule**:  
To achieve `glyph_ready`, the `runtime_ready` component must be installed first. This is established by the trajectory where `install_runtime` was executed before `install_glyph`, and the latter succeeded only after the former was completed. The irreversible failure rule (installing with missing prerequisites voids the image) implies that `runtime_ready` is a prerequisite for `glyph_ready` in this case.

**Applicability**:  
This rule applies when the target output is `glyph_ready` and the starting stock lacks `runtime_ready`. The trajectory confirms that installing `runtime` first enables subsequent `glyph` installation without voiding the image.

**Unresolved Cases**:  
- **Untested Possibility**: Could `glyph_ready` be achieved without `runtime_ready` if other prerequisites are met? (Not ruled out by this evidence.)  
- **Alternative Explanations**: The dependency might be specific to this work order’s configuration (e.g., supplier-locked releases or hidden prerequisites not observed here).  

**Preserved Context**:  
- `install_runtime` and `install_glyph` are independent legal installations but must be ordered to avoid failure.  
- Submission only occurs after `glyph_ready` is confirmed via inspection.  

This skill prioritizes prerequisite fulfillment for `glyph_ready` while acknowledging that single-instance evidence cannot generalize to all scenarios.
