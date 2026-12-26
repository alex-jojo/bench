# Preview and Print Verification Submission  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Pre-existing-output-submission for workstations where `preview_ready` and `print_ready` are already confirmed in `starting_stock`.  

## Possible Strategies  
1. Verify that `preview_ready` and `print_ready` are explicitly listed in `starting_stock`.  
2. Use `inspect` to confirm availability of required outputs.  
3. Submit directly using `submit_installation` without installing new components.  

## Retrieved Lessons  
- **dependency-cu10-cu10-r06**: Prerequisite verification is mandatory. Installing components already present in `starting_stock` risks voiding the image.  
- **dependency-cu10-cu10-r13**: Print installation requires prior components (`runtime`, `glyph`, `font`, `text`, `raster`), but these are already satisfied by `starting_stock`.  

## Execution Checklist  
1. **Inspect** the work image to confirm `preview_ready` and `print_ready` are in `available_outputs` (already present per `starting_stock`).  
2. **Submit** using `submit_installation` when both required outputs are verified.  
3. **Avoid** installing `preview` or `print` components if already present to prevent irreversible image voiding.  

## Cautions  
- Do not attempt to reinstall `preview` or `print` if they are already in `starting_stock` (installation of existing outputs voids the image).  
- Ensure `submit_installation` is used only after verifying both required outputs are confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.