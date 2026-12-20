# versioned-research-library-qa

带版本和段落引用的科研知识库问答 Skill（题目：`challenge-80dd5ddc`）

## 当前状态

- **作品名称**：versioned-research-library-qa
- **官方评测 Attempt**：`167473`
- **参评版本**：v1.0.0（对应本仓库 tag `attempt-167473`）
- **官方最终得分**：**68.6667 / 100**（`status=scored`、`final`、`outcome=partial`、`harbor_reward=0.68666667`、`trace_factor=1.0`）
- **仓库性质**：私有仓库。评审如需查看，请由仓库所有者向评审账号开放读取权限。

## 先看什么

- **评审说明（飞书文档正文）**：[deliverables/慧慧-带版本和段落引用的科研知识库问答-versioned-research-library-qa-167473.md](deliverables/慧慧-带版本和段落引用的科研知识库问答-versioned-research-library-qa-167473.md)
- **6 分钟现场演示讲稿**：[deliverables/六分钟现场演示讲稿-versioned-research-library-qa.md](deliverables/六分钟现场演示讲稿-versioned-research-library-qa.md)
- **演示辅助脚本**：[deliverables/demo_show.py](deliverables/demo_show.py)
- **Skill 本体**：[submission/SKILL.md](submission/SKILL.md)
- **合成实测材料**：[test-artifacts/synthetic_demo/result.json](test-artifacts/synthetic_demo/result.json)
- **官方结果摘要**：[deliverables/attempt_167473_official_result.json](deliverables/attempt_167473_official_result.json)
- **附件 Skill 压缩包**：[deliverables/versioned-research-library-qa-attempt-167473.zip](deliverables/versioned-research-library-qa-attempt-167473.zip)

## 这个 Skill 做什么

给定一个科研资料库（多格式文件、旧版/新版、重复副本、元数据登记表、权限限制等）和若干问题，本 Skill 会：

1. 盘点文件清单、大小、SHA-256、权限和类型；记录空文件/损坏/受限文件；
2. 从文件中抽取带页码、段落或行号的文字；
3. 识别重复副本、别名组、版本组与替代关系，审计并重建检索索引；
4. 回答问题并给出逐字核对的原文引用（文件、版本、段落/行号、原句、SHA-256）；
5. 对冲突证据保留双方引文，对无依据问题返回 `not_found` 并说明缺什么，不编造答案。

## 快速演示

```bash
python3 submission/scripts/kb_repair.py start \
  --case submission/assets/minimal-demo/case.json \
  --root submission/assets/minimal-demo \
  --work demo_work --out demo_out

python3 submission/scripts/kb_repair.py finalize \
  --case submission/assets/minimal-demo/case.json \
  --work demo_work --out demo_out

python3 deliverables/demo_show.py inventory demo_out/result.json
python3 deliverables/demo_show.py result demo_out/result.json

python3 submission/scripts/check_result_contract.py \
  --case submission/assets/minimal-demo/case.json \
  --result demo_out/result.json --check-files
```

## 目录结构

| 路径 | 内容 |
|---|---|
| `submission/` | 参评 Skill 包（v1.0.0，27 个 UTF-8 文本文件）：`SKILL.md`、5 个 Python 脚本、`references/`、`assets/minimal-demo/`、`SUBMISSION.md`、`VERSION.txt`、`GITHUB_URL.txt` |
| `deliverables/` | 飞书评审正文、6 分钟现场演示讲稿、演示辅助脚本 `demo_show.py`、Skill 附件 zip、README/测试说明、官方结果摘要、内部操作清单 |
| `test-artifacts/synthetic_demo/` | 由 v1.0.0 脚本在合成示意资料库上实际生成的输出（`result.json`、`REPORT.md`、清单、权限、版本图、日志等；非官方正式案例答案） |
| `task/` | 题目 `challenge-80dd5ddc` 的任务说明与元数据（`task.md`、`challenge.json`、`config.json`） |
| `dev/v1.1/` | 后续未评分开发版：修复默认分支 `searches` 空列表问题，并增加版本段落级差异；**不计入 Attempt 167473 成绩** |
| `trace.jsonl` | 本次真实会话导出的 ARM 轨迹（1,216 步，405 组配对工具调用，约 1.97 MB） |
| `playground-arm-v2.zip` | Attempt 167473 实际提交的 Playground bundle（SHA-256 `1066929cea7f6fc9c75595c807407701ce5ee9189ec783af68f16513865190da`） |

## 版本对应关系

- Tag `attempt-167473` 对应参评 Skill v1.0.0（原始评分 commit `86be765`）。
- 本私有仓库中的 `submission/` 保留参评 Skill 代码与文档；`submission/GITHUB_URL.txt` 已更新为本私有仓库 tag 链接。
- `dev/v1.1/` 的改进没有参与 Attempt 167473 的官方评分，不应把 68.6667 分归到 v1.1。
- 早前 Attempt 163012 因评测平台 Harbor 返回 `JudgeUnavailable` 得到 `evaluation_error`（`score_is_final=false`），不是有效成绩。