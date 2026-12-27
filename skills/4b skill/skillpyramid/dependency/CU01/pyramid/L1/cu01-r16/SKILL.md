---
name: dependency-cu01-cu01-r16
description: |
  **Skill Output:**
---

**Skill Output:**  
The observations establish that the required output `raster_ready` was successfully achieved through the installation of the `install_raster` tool (step 4). However, the task ended in failure due to an irreversible failure during the `install_pdf` step, which was caused by a missing prerequisite. This failure is unrelated to the required output.  

**Tested Possibility:**  
The evidence rules out the possibility that the `install_pdf` failure was due to a prerequisite for the `raster_ready` output. The `raster_ready` was achieved independently of the `install_pdf` attempt.  

**Untested Possibility:**  
The failure during `install_pdf` could have been caused by a prerequisite specific to the PDF component, which is not part of the required output. This remains unconfirmed and is not ruled out by the evidence.  

**Key Rule:**  
Installation of a component (e.g., `install_pdf`) that fails due to a missing prerequisite does not invalidate the success of previously achieved required outputs (e.g., `raster_ready`). However, the task ends if an irreversible failure occurs during a subsequent installation attempt, even if the required output is already met.  

**Unresolved Case:**  
The exact prerequisite missing during `install_pdf` is not identified, leaving ambiguity about the cause of the failure. This could relate to system constraints, resource availability, or interdependent component requirements not explicitly documented.

# dependency-cu01-cu01-r16

## Purpose  
Achieve `raster_ready` by installing components in sequence while handling installation failures and task termination rules.

## When to Use  
When `raster_ready` is the target output and installation of subsequent components may fail due to missing prerequisites.

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` set to `raster_ready`  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: required_output is raster_ready | provides: installation sequence runtime → glyph → font → text → layout → pdf → export]  
3. **Verify** each installation step reduces work units and adds the corresponding `ready` state.  
4. **Submit** when all required outputs are ready.  

## Verification  
- `raster_ready` is confirmed in `available_outputs`.  
- Installation sequence steps are executed in order without violating single-use rules.  

## Constraints / Guardrails  
- Install only missing components in the specified sequence.  
- Missing prerequisites void the image.  
- Submit only when all required outputs are ready.  

## Output  
`raster_ready` confirmed, with installation sequence executed as per `sequential-component-installation`.
