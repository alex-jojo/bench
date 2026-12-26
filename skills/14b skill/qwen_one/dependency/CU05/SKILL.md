

### Reusable Skill: Component Installation Order and Prerequisites

**Rule:**  
Each component installation (except `Runtime`) depends on prior installations of specific prerequisites. The correct sequence is:  
`Runtime` → `Glyph` → `Font` → `Text` → (`Layout`, `Raster`) → (`PDF`, `Print`, `Screen`) → (`Export`, `Preview`).  
Install only the missing prerequisites required for the `required_output`, in this order, before installing the target component.

**Applicability:**  
- **Success Cases:** All successful trajectories (e.g., `CU05-R01`, `CU05-R03`, `CU05-R11`) followed this sequence, installing prerequisites first.  
- **Failure Cases:** Failed attempts (e.g., `CU05-R02`, `CU05-R12`, `CU05-R14`) skipped prerequisites (e.g., installing `Export` without `Layout`/`PDF` or `Preview` without `Raster`/`Screen`).

**Unresolved Cases:**  
- The exact dependency graph for components like `Layout`, `Raster`, and `Screen` is not fully specified. For example, `Layout` may depend on `Text`, but `Raster` and `Screen` are interdependent.  
- No evidence clarifies whether `Layout` is required for `PDF` or `Print`, or if `Raster` is strictly required for `Screen` and `Preview`.

**Action Plan:**  
1. Use `inspect` to confirm existing outputs (e.g., `Runtime` in `CU05-R02`).  
2. Install missing prerequisites in the order:  
   `Runtime` (if missing) → `Glyph` → `Font` → `Text` → `Layout`/`Raster` (as needed) → `PDF`/`Print`/`Screen` → `Export`/`Preview`.  
3. Submit once the `required_output` is ready.  

**Counterexamples:**  
- Installing `Export` before `Layout`/`PDF` (e.g., `CU05-R02`) fails due to missing prerequisites.  
- Installing `Preview` without `Raster`/`Screen` (e.g., `CU05-R12`) fails.  

**Preserved Alternatives:**  
- If `required_output` is `Font`, install only `Runtime` → `Glyph` → `Font`.  
- If `required_output` is `Raster`, install `Runtime` → `Glyph` → `Font` → `Text` → `Raster`.  

**Key Insight:**  
Every component (except `Runtime`) requires prior installation of all components listed before it in the sequence. Skipping any step voids the image.