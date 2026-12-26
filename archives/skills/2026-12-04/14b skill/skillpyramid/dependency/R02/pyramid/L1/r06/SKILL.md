---
name: dependency-r02-r06
description: |
  Provisional Skill with Reused Mapping Workflow:
---

### Provisional Skill:  
**To deliver reporting-line detail (mapped_rows), first attach the account dictionary (`load_dictionary`), then reuse the shared `index-accounts-map-lines` skill to generate `mapped_rows`. Publication succeeds once `mapped_rows` is available.**

#### Observations:  
- Trajectory **R06** confirms that `load_dictionary` → [reuse skill: index-accounts-map-lines | when: mapping needed | provides: mapped_rows] → `publish` achieves the target output (`mapped_rows`) with optimal call efficiency (3/4 steps).  
- The required output `mapped_rows` was produced via the reused workflow and validated by successful publication.  
- No conflicts or voided candidates occurred, indicating prerequisites (e.g., `dictionary_attached`, `source_rows`) were met in sequence.  

#### Untested Possibilities vs. Ruled-Out Cases:  
- **Untested**: Alternative orders (e.g., bypassing `load_dictionary` if `dictionary_attached` was already present) are not evaluated here.  
- **Ruled Out**: Applying operations with missing prerequisites (e.g., reusing `index-accounts-map-lines` without `dictionary_attached` or `source_rows`) would void the candidate, but this was avoided in the trajectory.  

#### Limitations:  
This sequence is provisional; a single example cannot confirm it as an *always* valid rule. Other trajectories may require different steps depending on initial worksheet state or deliverable constraints.

## Workflow
1. Apply `load_dictionary` to produce `dictionary_attached`  
2. [reuse skill: index-accounts-map-lines | when: mapping needed | provides: mapped_rows]  
3. Apply `publish` when `mapped_rows` is available in `available_outputs`  

## Verification
Confirm `mapped_rows` appears in `available_outputs` after step 2 completes.  

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present  
- Cannot be applied if `mapped_rows` already exists  
- Avoids redundant operations by assuming no prior indexing/mapping via reuse reference

## Output
`mapped_rows` with reporting lines assigned to source postings
