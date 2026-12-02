

### Reusable Skill: Component Installation Dependencies

**Rule 1: Runtime as Base Prerequisite**  
- **Applicability**: All components except Runtime itself.  
- **Action**: If the starting_stock lacks `runtime_ready`, install it first.  
- **Evidence**: Trajectories like CU08-R03, CU08-R05, and CU08-R07 show that installing `runtime` is mandatory for subsequent components.  

**Rule 2: Sequential Dependency Chain**  
- **Applicability**: Components requiring prior installation of all preceding components in the sequence:  
  `Runtime → Glyph → Font → Text → Layout → Raster → PDF/Export/Print/Screen/Preview`.  
- **Action**: Install components in this order to avoid `missing_processing_prerequisite` failures.  
- **Evidence**:  
  - **Success**: CU08-R01 (Export) and CU08-R09 (PDF) installed components sequentially.  
  - **Failure**: CU08-R02 (Export) and CU08-R10 (PDF) failed by skipping prerequisites.  

**Rule 3: Component-Specific Prerequisites**  
- **Applicability**: Components with non-linear dependencies (e.g., `Preview` requires `Screen`, which requires `Text`).  
- **Action**: Follow component-specific chains:  
  - `Preview`: `Runtime → Glyph → Font → Text → Screen → Preview` (CU08-R11).  
  - `Screen`: `Runtime → Glyph → Font → Text → Screen` (CU08-R17).  
- **Evidence**: CU08-R12 (Preview) failed by skipping `Screen`.  

**Unresolved Cases**:  
- **Ambiguity in Prerequisite Depth**: Some components (e.g., `Layout`, `Raster`) may require overlapping prerequisites, but their exact dependency depth isn’t fully clarified. For example, does `Layout` require `Raster`? Trajectories suggest no, but this needs validation.  
- **Optional Components**: The role of components like `Screen` or `Print` in non-target workflows remains unclear.  

**Summary**: Always install `runtime` first, then follow the linear chain `Glyph → Font → Text → Layout → Raster`, and branch for target-specific components (e.g., `PDF`, `Export`, `Preview`). Inspect early if prerequisites are unclear.