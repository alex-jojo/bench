# Install Export and Preview Components

**Purpose**  
Install the Export and Preview components to satisfy the target output requirements of `export_ready` and `preview_ready`.

**Possible Strategies**  
Install the required components directly since they are not present in the starting stock and no prerequisites are specified.

**Retrieved Lessons**  
- Use direct installation for components not requiring additional prerequisites.  
- Verify component availability before submission.  

**Execution Checklist**  
1. **Install Export**: Execute `install_export` to produce `export_ready`.  
2. **Install Preview**: Execute `install_preview` to produce `preview_ready`.  
3. **Inspect Availability**: Use `inspect` to confirm both `export_ready` and `preview_ready` are in `available_outputs`.  
4. **Submit Installation**: Use `submit_installation` to finalize the work order once both outputs are verified.  

**Cautions**  
- Ensure no prerequisites are missing for the components being installed.  
- Monitor remaining work units and call limits.  
- Do not install components that are already ready to avoid voiding the image.