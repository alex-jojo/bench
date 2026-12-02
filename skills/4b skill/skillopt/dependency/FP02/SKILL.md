

Before publishing, verify all required outputs are present in available_outputs

If required_output is 'walls_with_openings', call 'cut_openings' first.

Always call 'extract_wall_axes' before 'split_intersections' when working with wall networks.

When required_output is 'complete_model', ensure 'build_floor_slabs' is called after 'cut_openings'.
