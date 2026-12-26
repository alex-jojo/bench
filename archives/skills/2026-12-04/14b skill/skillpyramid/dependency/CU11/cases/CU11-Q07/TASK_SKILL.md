# Export and Print Installation Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Install Export and Print components on a workstation with no pre-existing outputs, ensuring all dependencies are met and submitting only when both required outputs are ready.  

## Possible Strategies  
Install components in a sequence that validates prerequisites for Print (runtime, glyph, font, text, raster) and Export (runtime), then submit when both `export_ready` and `print_ready` are achieved.  

## Retrieved Lessons  
- **component-installation-with-dependency-chain-validation**: Installs components in sequence while validating prerequisites to avoid irreversible image voiding.  
- **dependency-cu11-cu11-r20**: Emphasizes immediate submission upon required output achievement.  
- **dependency-cu11-cu11-r13**: Print requires runtime, glyph, font, text, and raster in sequence.  

## Execution Checklist  
1. **Inspect** available outputs to confirm no components are already ready.  
2. **Install runtime** (prerequisite for Export and Print).  
3. **Install glyph**, then **font**, then **text**, then **raster** (prerequisites for Print).  
4. **Install export** (requires runtime).  
5. **Install print** (requires runtime, glyph, font, text, raster).  
6. **Submit** when both `export_ready` and `print_ready` are confirmed in `available_outputs`.  

## Cautions  
- Avoid installing components not required for `export_ready` or `print_ready` (e.g., `layout`, `pdf`).  
- Ensure work units are sufficient for installation attempts (11 units available).  
- Submit only when both required outputs are explicitly ready; installing unrelated components risks voiding the image.  

Current observations and environment feedback always override this skill.