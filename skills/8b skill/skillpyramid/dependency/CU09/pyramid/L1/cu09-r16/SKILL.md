---
name: dependency-cu09-cu09-r16
description: |
  Ensures prerequisite validation before raster installation using shared atomic capability
---

### Provisional Skill: Raster Installation Prerequisite Dependency  
**Supported Rules:**  
- **Raster installation requires prerequisite validation via shared atomic skill**  
- **Failure to validate prerequisites voids installation attempt**  

**Observations Establish:**  
- Raster installation failed due to missing prerequisites  
- Prior components (Glyph, Font, Text, Layout, Screen) were successfully installed  
- Starting_stock included runtime_ready but no other pre-installed components  

**Unresolved Cases:**  
- Specific prerequisite remains unidentified (potential candidates: print_ready, preview_ready)  
- Failure rules out prerequisite installation or tool absence  

**Applicability:**  
Applies to raster installation workflows requiring explicit prerequisite validation  

## Workflow  
1. [reuse skill: validate-component-prerequisites | when: before raster installation | provides: prerequisite validation]  
2. If validation succeeds, proceed with `install_raster`  
3. If validation fails, void image and end order  

## Verification  
Confirm prerequisite validation completes before raster installation attempt  

## Constraints / Guardrails  
- Must be called before raster installation with dependencies  
- Cannot validate implicit dependencies; prerequisites must be explicitly defined  
- Reuse ensures consistent prerequisite validation across workflows  

## Output  
- Confirms prerequisite availability or voids image on failure
