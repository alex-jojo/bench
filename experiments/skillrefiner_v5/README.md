# SkillRefiner v5 launch

Use the job's usual Python environment and stage its source, configuration and dispatcher in a fresh run directory. Select `boolean`, `state`, `multiselect` (interactive GB, PR and MR), or `dependency` (W and CU). From this release directory, run the following with the corresponding family and run path.

```sh
python install.py multiselect /path/to/fresh-run --dispatch
```

Omit `--dispatch` to prepare the run without starting any benchmark. Use `--check` to verify a previously prepared directory. For other SkillRefiner launchers using the shared benchmark package, use `python install.py repository /path/to/staged-checkout`, then invoke the benchmark entry point normally.

The installer preflights the patches against private copies of the source files before replacing any staged file. An incompatible staging tree stops submission. Reapplying the same release is idempotent. The family modes protect existing runs that already have results or a dispatch marker.

The run summary records `skillrefiner_protocol`, maps scored instances to `refinement_format_status`, and lists `partial_format_instances`. Per-instance scoring coverage and counts keep their usual meanings. A frozen skill with rejected refinement responses can still score all of its test cases.
