

### Skill: Sequential Processing for Floor-Plan Deliverables  
**Rules:**  
1. **Calibrate Sheets**: Start with calibrating east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to generate `east_metric` and `west_metric`.  
2. **Stitch Sheets**: Combine fragments into an assembled plan (`stitch_sheets`) to produce `assembled_plan`.  
3. **Extract Axes**: Extract wall axes (`extract_wall_axes`) to generate `wall_axes`.  
4. **Split Intersections**: Split axes at crossings (`split_intersections`) to create `split_axes`.  
5. **Weld Endpoints**: Join coincident endpoints (`weld_endpoints`) to form `wall_network`.  
6. **Trace Rooms**: Identify room boundaries (`trace_rooms`) to produce `room_boundaries`.  
7. **Build Floor Slabs**: Generate floor slabs (`build_floor_slabs`) if the target is `floor_slabs`.  
8. **Resolve Door Positions**: Locate openings (`resolve_door_positions`) if the target requires `door_positions`.  
9. **Cut Openings**: Cut scheduled openings (`cut_openings`) if the target is `walls_with_openings` or `complete_model`.  
10. **Publish**: Submit only after all required steps are completed in order, ensuring the target output (`floor_slabs`, `door_positions`, `walls_with_openings`, or `complete_model`) is in `available_outputs`.  

**Applicability:**  
- **Success Cases**: Trajectories like `R01`, `R03`, `R05`, `R09`, `R11`, `R12`, `R14`, `R16`, `R18`, and `R20` followed this sequence, achieving success.  
- **Failure Cases**: Trajectories like `R02`, `R04`, `R06`, `R07`, `R08`, `R10`, `R13`, `R15`, `R17`, and `R19` failed due to missing steps (e.g., unresolved door positions, uncut openings) or incorrect order (e.g., publishing before resolving door positions).  

**Unresolved Alternatives:**  
- **Optional Steps**: For targets like `floor_slabs`, steps like `resolve_door_positions` or `cut_openings` are not required. However, if omitted, the system may still accept publication if the target is explicitly `floor_slabs` (e.g., `R01`).  
- **Order Flexibility**: Some steps (e.g., `extrude_walls`) may be optional depending on the target, but their omission leads to rejection in cases requiring walls_with_openings (`R04`, `R17`).  

**Counterexamples:**  
- **R01**: Published successfully without resolving door positions or cutting openings because the target was `floor_slabs`.  
- **R02**: Failed to resolve door positions before publishing, violating the requirement for `complete_model`.  
- **R10**: Candidate void occurred due to missing steps, highlighting the need for strict order adherence.  

**Conclusion:**  
This skill ensures that all required steps are completed in the correct order, leveraging the availability of intermediate outputs. Resolving ambiguities requires checking the target output and ensuring all dependencies are met before publication.