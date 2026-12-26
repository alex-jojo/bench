

Before installing any component, use the 'inspect' tool to verify that all required prerequisites are present in the available_outputs list.

Install components in order of dependency: runtime_ready → text_ready → layout_ready → raster_ready.

If required_output is already available, skip installation steps and submit immediately.

If a component is already available in available_outputs, do not attempt to install it.
