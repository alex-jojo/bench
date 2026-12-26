# Archived Qwen3-4B skills

This snapshot contains 220 retired method and instance pairs from the December writer runs. Use these files for historical replay only. See [current coverage](../../../../skills/README.md) for new comparisons. The [earlier 4B collection](../../2026-12-04/4b%20skill/) has a separate manifest.

| Method | Groups | Reason for archival |
| --- | ---: | --- |
| [Trace2Skill](trace2skill/) | 171 | The protected-root prompt predates success-evidence analysis. Ten of these outputs also use earlier Floor Plan histories. |
| [Qwen Twenty](qwen_twenty/dependency/) | 12 | Earlier Floor Plan training histories |
| [SkillPyramid](skillpyramid/dependency/) | 7 | Earlier Floor Plan training histories |
| [SkillOpt v4](skillopt/dependency/) | 12 | Earlier Floor Plan training histories |
| [SkillRefiner v5](skillrefiner/dependency/) | 8 | Earlier Floor Plan training histories |
| [SkillState L2](skillstate/L2/dependency/) | 10 | Earlier Floor Plan training histories |

The earlier Floor Plan histories predate step rewards and cumulative progress. The table counts each group once. The twelve Qwen Twenty sets are frozen intermediates from the SkillPyramid runs. FP02, FP03, FP05, FP09 and FP11 have complete Twenty sets only. The original FP03 R05 and FP05 R15 texts contain mixed-language phrases.

The [manifest](coverage.json) identifies the source batch and receipt hashes. For SkillPyramid, the group digest covers the freeze receipt, which lists the twelve task skill hashes. For other methods the group digest covers the delivered skill. The [file checksums](SHA256SUMS) cover the entire collection except the checksum file itself. Verify them with `sha256sum -c SHA256SUMS` from this directory.
