# Archived skills

These files support historical replay. Select inputs for new runs from [current skills](../../skills/README.md). An absent current skill stays absent even when this archive contains the same instance.

| Collection | Contents | Source |
| --- | --- | --- |
| [December 2–4](2026-12-04/) | Complete original publications for [4B](2026-12-04/4b%20skill/), [8B](2026-12-04/8b%20skill/), [14B](2026-12-04/14b%20skill/), [Sol High](2026-12-04/sol%20high/) and [Astra XHigh](2026-12-04/Astra%20xhigh/). Each directory retains its published coverage and checksums. | [Before the Meeting Room and Onboarding Letter changes](https://github.com/alex-jojo/bench/tree/ed910bae794c4bdc0a86acd123afe4abaea98bd5/skills) |
| [December 17–19](2026-12-19/8b%20skill/) | All 192 earlier 8B Trace2Skill outputs, twelve SkillRefiner v1 merges and the previous Floor Plan inputs for all nine methods, including SkillState L1 and L2. Overlapping files are stored once. [Coverage](2026-12-19/8b%20skill/coverage.json) and [checksums](2026-12-19/8b%20skill/SHA256SUMS) cover this subset. | [Before Floor Plan process feedback](https://github.com/alex-jojo/bench/tree/f40dfb832595de7bce2b3bde5b600f28975f9df1/skills/8b%20skill) |
| [December 26 · 4B](2026-12-26/4b%20skill/) | 171 protected-root Trace2Skill outputs and 49 additional Floor Plan groups from five other methods. All 220 groups are for historical replay. | [Source batches and receipt hashes](2026-12-26/4b%20skill/coverage.json) and [checksums](2026-12-26/4b%20skill/SHA256SUMS) |
| [December 26](2026-12-26/8b%20skill/) | [FP01 SkillRefiner v2 retry](2026-12-26/8b%20skill/skillrefiner_v5_instance_rules_v2/dependency/FP01/SKILL.md) that used the earlier trajectories, its [record](2026-12-26/8b%20skill/skillrefiner_v5_instance_rules_v2/coverage.json) and [checksums](2026-12-26/8b%20skill/SHA256SUMS). | [Before the archive move](https://github.com/alex-jojo/bench/tree/526389c03e690652d0725e3fb74b05148de14b40/skills) |

The dates identify the publication snapshots. A later merge can still use an earlier dataset. Use the source revision and recorded skill hashes when replaying a score. Run `sha256sum -c SHA256SUMS` inside the corresponding model directory to verify the files. The [Sol and Astra review manifest](../../evaluation/skill_fidelity/manifest.json) resolves its inputs here.
