---
name: dependency-cu03-cu03-r05
description: |
  Provisional Skill: Glyph Installation Prerequisite
---

### Provisional Skill: Glyph Installation Prerequisite

**Supported Rule**:  
Installing the Glyph component requires the Runtime component to be installed first. This is inferred from the trajectory where `install_runtime` was executed before `install_glyph`, and the system did not void the image or reject the Glyph installation. The availability of `runtime_ready` preceded `glyph_ready` in the `available_outputs` list, suggesting a dependency.

**Applicability**:  
This rule applies when the target output is `glyph_ready` and the starting stock lacks `runtime_ready`. The trajectory demonstrates that installing Runtime first enables Glyph installation without voiding the image.

**Unresolved Cases**:  
- **Untested Possibility**: Could Glyph be installed independently if Runtime is not present? This remains untested, as the trajectory does not attempt Glyph installation without Runtime.  
- **Evidence-Ruled-Out Case**: Installing Glyph without Runtime would likely fail (as implied by the system’s "missing prerequisite" rule), but this was not explicitly tested in this instance.  

**Preserved Alternatives**:  
Other dependencies (e.g., Font or Layout) might also be prerequisites for Glyph in different contexts, but this trajectory does not confirm or rule them out. The focus here is on the confirmed Runtime-Glyph relationship.
