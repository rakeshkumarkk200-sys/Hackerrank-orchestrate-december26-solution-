# Evaluation Report — HackerRank Orchestrate December 2026

- **Input dataset:** `marketing_requests.csv` (500 requests)
- **Evaluated output:** `output.csv`
- **Overall PASS:** 500/500 (100.0%)
- **Overall FAIL:** 0/500
- **Evidence PASS:** 500/500
- **Reasoning PASS:** 500/500
- **Decision PASS:** 500/500

## Per-Case Verdicts

| case_id | Verdict | Evidence | Reasoning | Decision | Steps / Audit Summary | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| case_36 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_37 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_38 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_41 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_43 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_44 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_46 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_47 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_48 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_49 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_50 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_52 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=15, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_54 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_55 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_57 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_58 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_59 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_60 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_61 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; differs from deterministic baseline {('ad_63', 'scope_1087'): 140.0} (verify constraint override). |
| case_62 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_63 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_64 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; differs from deterministic baseline {('ad_131', 'scope_1089'): 120.0} (verify constraint override). |
| case_65 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_67 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_68 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_70 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_71 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=14, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_72 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_73 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_74 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_75 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_76 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_77 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_78 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_80 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_81 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_82 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_83 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_85 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_86 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_87 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_88 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_89 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_90 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_91 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_93 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_94 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_99 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_100 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=13, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_101 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_102 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_103 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; differs from deterministic baseline {('ad_54', 'scope_1115'): 130.0} (verify constraint override). |
| case_106 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_107 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_109 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_111 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_112 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_113 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=15, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_114 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_115 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_116 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; differs from deterministic baseline {('ad_71', 'scope_374'): 150.0} (verify constraint override). |
| case_117 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_118 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_119 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_121 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=13, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_122 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_123 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_124 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_126 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=18, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_127 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=18, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_128 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_129 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_131 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_132 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_133 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_134 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_135 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_138 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_139 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_140 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_141 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_142 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_143 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_145 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_147 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_148 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_149 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_150 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_151 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_152 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_153 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_155 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_156 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_157 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_158 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_160 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_161 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_162 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_164 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_165 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_166 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_168 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_169 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_170 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_171 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; differs from deterministic baseline {('ad_67', 'scope_1151'): 145.0} (verify constraint override). |
| case_172 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_173 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_175 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_176 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_177 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_178 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_179 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_180 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_182 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_183 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_184 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_188 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_189 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_190 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_191 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_192 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_193 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_195 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=14, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_196 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_197 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_198 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=14, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_199 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_200 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_201 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=16, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_202 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_205 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=17, allocs=2 | All checks passed; differs from deterministic baseline {('ad_63', 'scope_1392'): 85.0} (verify constraint override). |
| case_207 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=15, allocs=2 | All checks passed; differs from deterministic baseline {('ad_131', 'scope_1394'): 70.0, ('ad_132', 'scope_1395'): 50.0} (verify constraint override). |
| case_208 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_209 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_210 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_211 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_212 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_213 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_214 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_215 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_216 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_217 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_218 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_219 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_221 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=2 | All checks passed; differs from deterministic baseline {('ad_139', 'scope_1396'): 75.0, ('ad_140', 'scope_1397'): 55.0} (verify constraint override). |
| case_222 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_224 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=9, allocs=2 | All checks passed; differs from deterministic baseline {('ad_98', 'scope_1399'): 75.0} (verify constraint override). |
| case_225 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_226 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_227 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_228 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_229 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_231 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=4, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_232 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_233 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_234 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=4, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_235 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_236 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; differs from deterministic baseline {('ad_13', 'scope_1179'): 105.0, ('ad_12', 'scope_1179'): 25.0} (verify constraint override). |
| case_237 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_238 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=4, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_240 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_241 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; differs from deterministic baseline {('ad_210', 'scope_1186'): 140.0} (verify constraint override). |
| case_242 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_243 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_244 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_245 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_246 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=18, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_247 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_249 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=18, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_250 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_251 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_253 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_254 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_255 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_256 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=15, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_257 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_258 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=15, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_260 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_261 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=15, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_263 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_264 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_265 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_266 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_267 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; differs from deterministic baseline {('ad_46', 'scope_1194'): 120.0} (verify constraint override). |
| case_268 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_270 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_272 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_273 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_274 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_275 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_276 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_277 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_281 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_282 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_283 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_285 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_287 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_288 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_289 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_290 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_291 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_293 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; differs from deterministic baseline {('ad_13', 'scope_291'): 62.0, ('ad_12', 'scope_292'): 58.0} (verify constraint override). |
| case_294 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_295 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_296 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_297 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_298 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_299 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_300 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_302 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_303 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_304 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=4, allocs=1 | All checks passed; differs from deterministic baseline {('ad_123', 'scope_1227'): 155.0} (verify constraint override). |
| case_305 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_306 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_307 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_308 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_309 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_311 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_312 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_313 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=5, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_314 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_315 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=5, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_316 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_317 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_318 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_319 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=9, allocs=2 | All checks passed; differs from deterministic baseline {('ad_37', 'scope_1405'): 92.0} (verify constraint override). |
| case_320 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=8, allocs=2 | All checks passed; differs from deterministic baseline {('ad_118', 'scope_1408'): 85.0} (verify constraint override). |
| case_322 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_323 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_325 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_326 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; differs from deterministic baseline {('ad_58', 'scope_1240'): 135.0} (verify constraint override). |
| case_327 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_328 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=8, allocs=2 | All checks passed; differs from deterministic baseline {('ad_118', 'scope_1410'): 85.0} (verify constraint override). |
| case_329 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_330 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=15, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_331 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_332 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=2 | All checks passed; differs from deterministic baseline {('ad_46', 'scope_1411'): 70.0, ('ad_47', 'scope_1412'): 50.0} (verify constraint override). |
| case_333 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=2 | All checks passed; differs from deterministic baseline {('ad_71', 'scope_1414'): 65.0} (verify constraint override). |
| case_334 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_335 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_336 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_337 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_339 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_340 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_342 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_343 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_346 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_347 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_348 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_349 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_350 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_351 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_352 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=14, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_353 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=15, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_354 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_355 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_358 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_359 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_360 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_361 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_362 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_364 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_365 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_366 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_367 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_370 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_371 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_372 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_374 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_375 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=2 | All checks passed; differs from deterministic baseline {('ad_113', 'scope_1415'): 82.0, ('ad_114', 'scope_1416'): 63.0} (verify constraint override). |
| case_376 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_377 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_378 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_379 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_380 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_382 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_383 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_384 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_385 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_386 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=2 | All checks passed; differs from deterministic baseline {} (verify constraint override). |
| case_387 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_388 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_389 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_390 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_391 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=18, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_392 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_393 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_394 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=20, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_395 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_396 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_397 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_398 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_399 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_400 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_401 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_402 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_404 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_406 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_407 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_408 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_409 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_411 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_412 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_413 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_414 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_415 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_416 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_417 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_418 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_419 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_421 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_422 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_423 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_424 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_425 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_426 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_427 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_429 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_430 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_431 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=8, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_432 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_433 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=1, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_434 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_435 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_436 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_437 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_438 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_440 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_441 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_442 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_443 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_444 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_446 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_447 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_448 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_449 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_450 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_451 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_452 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_453 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_454 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_455 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_456 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_457 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_458 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_459 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_460 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_461 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_462 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_463 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_464 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_465 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_466 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_467 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_468 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_469 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_470 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_471 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_472 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_473 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_474 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_477 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_479 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_480 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_481 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_482 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_483 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_484 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_485 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_486 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_487 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_488 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_490 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_491 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_492 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_494 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_495 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_497 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_498 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_499 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_500 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_501 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_502 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_503 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_505 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_507 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_510 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_512 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_513 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_514 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_515 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_516 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_517 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_518 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_519 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_520 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_521 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_522 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_523 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_525 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_526 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_528 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_529 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_531 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_532 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_533 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_534 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_535 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_536 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_537 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_538 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_539 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_541 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_542 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_543 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_544 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_545 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_546 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_547 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_548 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_550 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_551 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_552 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_553 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_554 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_555 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_556 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_557 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_559 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_561 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_562 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_565 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_567 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_568 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_569 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=6, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_570 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_571 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_572 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_573 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_574 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_575 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_576 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_577 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_578 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_579 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_580 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_581 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_582 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_584 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_585 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_586 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_587 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_588 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_589 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_590 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_591 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_592 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_593 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_595 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_596 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_597 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_598 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=10, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_599 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_600 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_601 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_602 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_603 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_604 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_605 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_606 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_607 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_608 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_609 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_610 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_611 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=4, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_612 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_613 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_614 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=12, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_617 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_618 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_619 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_620 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_621 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_622 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_624 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=16, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_625 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_626 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_627 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=13, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_628 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=2 | All checks passed; matches optimal deterministic allocation. |
| case_629 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=9, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_631 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=3, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_632 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_634 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=0 | All checks passed; matches optimal deterministic allocation. |
| case_635 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=7, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_638 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_639 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=11, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_640 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_641 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_642 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
| case_643 | **PASS** | PASS | PASS | PASS | trace_events=3, dm_rows=2, refs=10, allocs=1 | All checks passed; matches optimal deterministic allocation. |
