# 北大专场学术效率赛｜Skill 作品提交

> 本文件写给评审。文中的具体例子来自本作品自带的合成示意资料库 `assets/minimal-demo/`，不是官方固定案例；官方成绩只对应 Attempt 167473（v1.0.0）。文末列出复现方式、附件与版本对应关系。

## 作品介绍

- **作品名称**：versioned-research-library-qa（带版本和段落引用的科研知识库问答 Skill）
- **一句话介绍**：这个 Skill 让 AI 先看清一个科研资料库里有哪些文件、哪些是旧版本、哪些只是重复副本，再根据原文回答问题；每条结论都要给出原文句子和位置，找不到依据或资料互相矛盾时直接说明。
- **所属领域**：科研资料管理、带来源引用的知识库问答
- **作者**：慧慧（Playground 账号名）
- **作品版本**：v1.0.0（官方评测 Attempt 167473；GitHub tag `attempt-167473`）
- **作品链接**：https://github.com/XwDun/versioned-research-library-qa/tree/attempt-167473

---

## 先看一个具体例子：它到底做了什么？

本作品自带一个只有 9 个文件的合成资料库 `assets/minimal-demo/library/`（内容全部虚构，只用于演示）。这 9 个文件分别模拟了科研资料库里常见的几类情况：

| 文件 | 文件里写了什么 | 本 Skill 对它做了什么 |
|---|---|---|
| `protocol_v1.md` | 旧版实验方案：主实验样本量 96 孔，化合物 X 产率 61.0% | 识别为 v1，状态标为 `superseded`（已被替代） |
| `protocol_v2.md` | 新版实验方案：主实验样本量 144 孔，产率 73.5% | 识别为 v2，状态标为 `current`（现行版本） |
| `archive/protocol_v2_copy.md` | 内容与 `protocol_v2.md` 完全相同 | 计算两个文件的 SHA-256（文件内容指纹）后发现相同，标为重复副本/别名，**不把它当成新版本** |
| `version_notes.md` | 管理员写的版本说明：`The current version of the Assay Protocol is protocol_v2.md.`；`protocol_v2.md supersedes protocol_v1.md.` | 从这两句话建立版本关系：现行版是 v2，v2 替代 v1，并把原句作为证据保存 |
| `metadata.csv` | 登记表：文件、别名、版本、状态、权限、负责人、替代关系 | 把登记表每一行对应到实际文件；例如登记 `protocol_v2.md` 的 `supersedes` 是 `protocol_v1.md` |
| `validation_a.md` | 验证队列测得化合物 X 产率 73.5% | 作为原文证据保存 |
| `validation_b.md` | 验证队列测得化合物 X 产率 68.0% | 与 `validation_a.md` 的数值冲突，两个来源都保留 |
| `catalog.json` | 一份有问题的旧目录：给 `protocol_v1.md` 写了错误的 SHA-256；引用了不存在的 `missing_old.md`；还漏掉了 5 个实际文件 | 备份旧目录，记录哈希不符、悬挂引用、未索引文件等问题，再用当前实际文件重建检索索引 |
| `empty.txt` | 0 字节，没有任何内容 | 记录为空文件并跳过，不猜内容、不编造 |

配套的 `case.json` 里有 8 个问题。下面是 v1.0.0 在这个合成资料库上的**实际输出摘录**（不是设想）：

| 问题 | Skill 给出的状态和回答 | Skill 给出的证据 |
|---|---|---|
| Q1：现行方案里主实验的样本量是多少？ | `answered`：`The main assay uses a sample size of 144 wells. [C1]` | 引用 `library/protocol_v2.md`，版本 v2 / `current`，定位 `Assay Protocol v2.0 > 1. Sample preparation ¶3 L11`，原文逐字为 `The main assay uses a sample size of 144 wells.`，并带该文件 SHA-256 |
| Q2：哪个文件是现行方案？它替代了哪个旧版本？ | `answered`：现行版是 `protocol_v2.md`，它替代 `protocol_v1.md`；`archive/protocol_v2_copy.md` 是副本不是新版本 | 引用 `version_notes.md` 的原句，以及版本组、替代边和重复组记录 |
| Q3：验证队列测得的化合物 X 产率是多少？ | `conflicting_evidence`：`validation_a.md` 写 73.5%，`validation_b.md` 写 68.0%，两边都列出，不替用户选一个，也不取平均 | 两条引文分别指向 `validation_a.md` 和 `validation_b.md` 的具体段落和原句 |
| Q4：2025 年重复实验的 p 值是多少？ | `not_found`：可读资料里没有依据；`missing_evidence` 写明缺少覆盖该问题的来源文件，未匹配到 2025 / replication / p-value 等关键词 | 不给假引文 |
| Q7：资料库里文件的权限/可读情况如何？ | `answered`：9 个文件，8 个可读，1 个异常（`empty.txt` 为空文件，虽然权限位可读但没有内容） | 引用脚本根据文件权限和状态生成的访问记录，并明确标注这是元数据记录、不是原文 |

**一句话总结这个项目做了什么**：它把一堆科研文件整理成一份带哈希、权限、版本关系、重复关系和检索索引的清单；当用户提问时，它先找原文段落，再给出带具体文件、版本、段落/行号和原文引用的回答；找不到、版本旧、资料冲突或文件读不了时，它明确说出来。

---

## 第一部分｜Must Have（必须提供）

### 一、好任务

#### 1.1 解决什么问题？

假设一个课题组把实验方案、验证记录和登记表都放在一个共享文件夹里。文件夹里有新版方案 `protocol_v2.md`，也有没删掉的旧版 `protocol_v1.md`，还有一份内容一模一样但名字带 copy 的副本；两份验证记录对同一个产率给出了不同数字。

这时候，研究人员问 AI 几个很普通的问题：

- 主实验的样本量是多少？
- 哪个方案是现行版？它替代了哪个版本？
- 验证队列测出来的产率是多少？
- 2025 年补充实验的 p 值是多少？

普通 AI 很容易给出一个读起来很顺的回答，但常见毛病是：引用了已经被替代的旧版数值（96 而不是 144）；把副本当成另一个版本；面对两份互相矛盾的数字只挑一个说；资料里根本没有 p 值，却编一个出来；或者虽然答对了，但读者不知道这句话到底出自哪份文件的哪一段、是第几版。

本作品要解决的就是这四个问题：**答得对、引得到原文、分得清版本和副本、没有依据时敢说没有**。它服务的是需要整理科研资料、核对版本、追溯证据的科研人员，以及调用这个 Skill 的 AI Agent。

#### 1.2 具体任务是什么？

- **任务目标**：给定一个资料库和若干问题，本 Skill 要完成四件事：
  1. 列出资料库里实际有哪些文件、多大、SHA-256 是多少、能不能读；
  2. 把每个文件里的文字抽取出来，并记录段落、页码或行号，方便回查；
  3. 根据文件内容和登记表找出重复文件、别名、版本关系（哪个替代哪个、哪个是现行版），同时检查已有目录/索引中的错误；
  4. 回答 `case.json` 中的问题，每个关键结论给出原文引用和位置；没有依据、证据冲突、权限不足或文件损坏时如实标注。

- **输入材料**：
  - 官方评测时，平台把案例输入放在 `/input/case.json`、`/input/task.md` 和 `/input` 下的实际资料文件中（可能是 PDF、DOCX、XLSX、PPTX、Markdown、TXT、CSV、JSON、HTML 等）。官方 3 个固定案例的原始文件由评测环境注入，本作品不附带它们的副本，也不编造其内容。
  - 本仓库自带可复现的合成示意任务 `assets/minimal-demo/`：9 个纯文本资料文件、`case.json`（8 个问题与输出字段要求）、`task.md` 和 `expected_schematic.json`（明确标注为示意输出）。

- **任务要求 / 调用方式**：

```bash
python3 /skills/weekly-skill/scripts/kb_repair.py start \
  --case /input/case.json --root /input --work /app/work --out /app/output

# Agent 阅读 brief.md 和实际材料；对不确定的问题可用 search / ask / show 查看证据；
# 必要时把复核后的答案、补充操作写入 /app/work/answers.json，或用 ingest-text 回填 OCR 文本。

python3 /skills/weekly-skill/scripts/kb_repair.py finalize \
  --case /input/case.json --work /app/work --out /app/output

python3 /skills/weekly-skill/scripts/check_result_contract.py \
  --case /input/case.json --result /app/output/result.json --check-files
```

- **预期结果**：
  - 主结果文件 `/app/output/result.json`，必须包含原 `case_id` 和 `case.json` 要求的全部 `output_contract` 字段。
  - 对每个问题给出：`status`（回答状态，如 `answered` / `conflicting_evidence` / `not_found` / `permission_denied`）、`answer`（答案文本）、`claims`（关键论断）、`citations`（每条引文包含 `doc_id`、`path`、`sha256`、`version`、`version_status`、`locator`、`quote`）和 `missing_evidence`（缺什么证据）。
  - 配套文件：`inventory.json`（文件清单）、`metadata.json` / `metadata.csv`（元数据）、`duplicates.json`（重复组）、`version_graph.json`（版本组和替代关系）、`permissions.json`（权限）、`evidence_index.json`（引文索引）、`search_index.sqlite`（检索索引）、`operations_log.jsonl`（操作日志）、`recovery_log.json`（恢复记录）、`REPORT.md`（可读报告）等。
- **怎样算做得好**：
  1. 不看原文件，评审只凭 `result.json` 里的文件名、SHA-256、版本、段落/行号和原句，就能打开对应文件核对；
  2. 不把旧版数值当作现行结论，不把重复副本当作新版本；
  3. 资料里没有依据的问题，回答明确说没有，并指出缺哪类资料；
  4. 另一名 Agent 或人拿着相同的 `/input` 和本 Skill，可以复跑得到可核对的结果。

### 二、好作品

#### 2.1 实际做出了什么？

本作品是一个可以被 AI Agent 直接调用的 Skill 文件夹 `versioned-research-library-qa` v1.0.0，包含 27 个 UTF-8 文本文件，共约 377 KB。它只依赖 Python 3.8 及以上版本的标准库；如果环境里有 `pdftotext`、`tesseract` 等工具，可以额外提升 PDF/OCR 抽取效果，没有这些工具也能处理文本、Markdown、CSV、JSON、HTML 和常见 Office 文件。

| 文件 | 它负责什么 |
|---|---|
| `SKILL.md` | 写给 Agent 的说明书：什么时候用这个 Skill、按什么顺序运行命令、答案可以有哪些状态、遇到旧版本/重复副本/权限受限/文件损坏时怎么处理、时间和调用预算不够时怎么保留部分结果 |
| `scripts/kb_repair.py` | 主程序入口，提供 `start`、`finalize`、`search`、`ask`、`show`、`contract`、`organize`、`ingest-text` 等命令 |
| `scripts/kb_core.py` | 负责读输入：找出所有文件、计算 SHA-256、检查权限、把 PDF/DOCX/XLSX/PPTX/文本等抽成带段落和页码的文字 |
| `scripts/kb_index.py` | 负责整理和检索：找重复/别名、建版本关系、把文字切块建 SQLite 索引、对问题找相关段落、检查数值冲突、生成草稿回答 |
| `scripts/kb_contract.py` | 负责按 `case.json` 的 `output_contract` 要求，把结果放到评审期望的字段名下 |
| `scripts/check_result_contract.py` | 独立的检查脚本：检查 `case_id` 和契约字段是否齐全、答案是否有引文、引文是否真在原文里、产物文件是否存在 |
| `references/*.md` | 5 份参考说明：输出字段约定、证据与回答规则、版本/权限/恢复规则、边界情况、评测清单 |
| `assets/minimal-demo/` | 合成示意资料库、8 个示例问题、运行命令和示意输出（全部标明非正式答案） |

**怎么运行**：把本文件夹放到 `/skills/weekly-skill`（或任意可读路径），然后执行上面 1.2 的三条命令。`start` 会立刻在 `/app/output/` 写出一个诚实的草稿版 `result.json` 和清单/索引；Agent 看完材料、补充或修正答案后运行 `finalize`，程序再逐条核验引文并写出最终 `result.json`。如果 Agent 不写额外的 `answers.json`，`finalize` 会使用自动草稿，并重新核验。

#### 2.2 有什么好方法？

下面每一条都说明本 Skill 具体做了什么，而不是只列名词。

1. **先把版本关系弄清楚，再回答内容问题。**
   本 Skill 会读两类线索：一类是文件里的显式信息，例如 frontmatter 的 `status: current`、`metadata.csv` 的 `status` 和 `supersedes` 列；另一类是管理员写的版本说明，例如 `protocol_v2.md supersedes protocol_v1.md`。它把这两类线索的原文句子保存为证据，再建立「谁替代谁、谁是现行版」的版本图。只有当文件里没有明确说法时，它才根据文件名里的 v1/v2 或日期推断，并明确标注这是推断、需要人工复核。

2. **重复文件和版本是两回事。**
   本 Skill 对每份文件计算 SHA-256（可以理解为文件内容的唯一指纹）。两个文件指纹完全一样，就记为一个重复组，选一个作为主文件，另一个标为它的副本/别名，并继承主文件的版本状态；它不会因为文件名里带 copy 或 v2 就凭空造出一条新版本关系。对内容很像但不完全一样的文件，它会计算文本片段的相似度，只有相似度超过阈值才标为「近重复」，供人工判断。

3. **把原文和脚本生成的摘要分开，避免把推断当成原文。**
   资料库里的清单汇总、权限说明、重复组描述、版本组描述，这些文字不是原文件里写的，而是脚本根据文件算出来的。本 Skill 把它们单独标成 `derived_*` 类型的记录，并注明来自清单/元数据推导；真正来自文件的段落则保留原来的页码、段落号和行号。回答问题时，如果一个结论来自脚本生成的摘要，引用里会标 `metadata_only`，读者一眼能看出它不是原文。

4. **答案里的引用必须能回到原句。**
   Agent 或草稿给出答案后，`finalize` 会做三件事：先在文件清单里找到被引用的文件，确认 SHA-256 没写错；再到该文件抽取出来的文字里逐字查找引用句（只忽略多余空格和换行）；最后把版本、段落号、行号、页码范围自动补全或校正。如果 Agent 自己写的页码或版本号与原文匹配结果不一致，程序会以实际匹配到的段落为准覆盖，并把 Agent 原来写的值保存在 `supplied_coordinates` / `supplied_version_values` 里方便追查。如果引用的句子根本不在原文里，这条引文会被判为无效，整个结果会从 `success` 降为 `partial`。

5. **回答分状态，允许说「不知道」和「互相矛盾」。**
   本 Skill 要求每个问题必须落在以下状态之一：`answered`（有现行版本原文支持）、`answered_with_caveat`（有证据但覆盖不完整）、`answered_with_version_caveat`（只有旧版/草稿支持，需提醒）、`conflicting_evidence`（两个当前来源给出相似句式但不同数字或相反结论）、`insufficient_evidence`（只有弱相关片段）、`not_found`（可读资料里没有依据）、`permission_denied`（可能相关但文件不可读）、`unreadable`（损坏或空文件）。后四种状态必须写明缺什么证据，不能只给一个空答案。

6. **不越权读取，也不假装文件读过。**
   在 Linux/POSIX 环境里，本 Skill 会检查文件本身有没有读权限位、父目录有没有进入权限位；如果文件是符号链接并且指向输入目录之外，它只记录这个情况，不读取目标内容。对损坏文件、空文件、无文字层的扫描 PDF，它会记录失败原因；如果环境提供了 OCR 工具，Agent 可以把识别出的文字通过 `ingest-text` 回填，程序会把它标为 OCR 文本、低置信度，再重新建索引。

7. **已有的旧目录/索引不直接相信，先审计再重建。**
   如果资料库里本来就有 `catalog.json`、`metadata.csv` 或 SQLite 索引，本 Skill 先把它们备份到 `/app/work/backups/`，再逐条检查：登记表引用的文件是否存在、写的哈希和实际文件是否一致、有没有重复登记、有没有实际文件没被登记。检查结果写入 `recovery_log.json` 和操作日志；之后本 Skill 根据当前实际可读的文件重新建检索索引。

8. **按题目的输出要求装配结果。**
   不同的 `case.json` 可能用不同的 `output_contract` 写法：可能是列表、字典、带 `fields` 的对象，也可能是 JSON Schema。本 Skill 会先解析题目要求的字段名，再把已经算出来的清单、元数据、版本、重复、权限、答案、引文、操作记录等放到对应字段下。对实在对不上名的字段，它不会编一个值填进去，而是留给 Agent 在 `answers.json` 的 `contract_fields` 里填真实内容；如果仍为空，结果状态会保持诚实的 `partial` 并在 `contract_coverage` 里列出缺哪个字段。

### 三、好效果

#### 3.1 效果怎么样？

**官方评测（Attempt 167473，v1.0.0，对应 GitHub commit 86be765）**

- 状态：`scored`（已评分）、`final`（最终）、`outcome=partial`
- 最终得分：**68.6667 / 100**
- Harbor：`harbor_status=scored`，`harbor_reward=0.68666667`，`trace_factor=1.0`
- 平台给出的摘要：`Received and graded in full. Solid — refine for a more complete and rigorous solution.`
- 评审可见的官方结果为总分与摘要；官方 3 个固定案例的逐案产物、基础 Agent 裸跑结果与分项分数由平台统一生成和保留，本说明不编造未获得的数据。

| 对比项目 | 加载本 Skill（Attempt 167473） | 基础 Agent 裸跑 |
|---|---|---|
| 模型及档位 | `deepseek-v4.1-flash-1214`，harness `dsh` | 平台统一对照（本说明不代填） |
| 任务完成情况 | 官方完成评分：68.6667/100，outcome=partial；本地合成 demo 8/8 问题有正确状态 | 由平台统一生成 |
| 实际效果 | Harbor 状态 `scored`、`trace_factor=1.0`；合成测试 13/13 条引文逐字通过；能识别版本边、重复组、数值冲突和缺证 | 由平台统一生成，作者不自行声明 |
| 原始产物或链接 | GitHub tag `attempt-167473`；`test-artifacts/synthetic_demo/`；附件 Skill 压缩包 | 由平台统一生成 |
| 耗时、Token 消耗 | 真实会话轨迹 1,216 步、405 组配对工具调用、1.97 MB；轨迹中累计 token 记录约 1.15 亿（包含缓存输入，不是计费口径）；官方未返回计费数据 | 由平台统一生成 |

**本地合成消融对照（说明方法是否真的有用，但不是官方基础 Agent 对照）**

为了看清本 Skill 的各个设计是不是有用，我在 `assets/minimal-demo` 的 8 个合成问题上做了一个很朴素的对照：朴素基线只从普通正文段落里取「和问题最像的一段」直接当答案，不看版本状态、不找重复副本、不用登记表和权限摘要、也不检查冲突。结果如下：

| 指标 | 朴素 top-1 基线 | 本 Skill v1.0.0 |
|---|---|---|
| 8 个问题里给出完整或部分正确答案 | 2/8：Q1 答对 144；Q2 只说中现行版是 v2，没说出它替代 v1 | 8/8：6 个 `answered`，Q3 为 `conflicting_evidence`，Q4 为 `not_found` |
| Q3 的两个冲突数字是否都指出 | 0/1：只取到 73.5%，漏掉 68.0% | 1/1：73.5% 和 68.0% 两条引文都保留 |
| Q5–Q8（登记表别名、重复、权限、清单）是否给出完整回答 | 未覆盖 | 覆盖 |
| 引文有没有逐字核对 | 未做 | 13/13 通过，0 条无效 |

**本地可复现验证记录（由 v1.0.0 同版本脚本在合成资料上实际运行，非官方成绩）**

- 合成 demo：`start` + `finalize` + `check_result_contract.py --check-files` 通过；9 个文件、8/8 问题状态正确、13/13 条引文有效；检出 1 个精确重复/别名组、1 条显式版本替代边、1 个数值冲突、1 个 `not_found`、1 个空文件跳过。
- 多格式抽取：PDF、DOCX、XLSX、PPTX、Markdown 共 5 个文件全部抽取成功，9/9 条引文有效，契约检查通过。
- 引文篡改测试：把引文句子改掉或把 SHA-256 写错，`finalize` 会判为无效并把结果降为 `partial`，独立检查脚本报错。
- 权限与 OCR 回填：对不可读文件，只允许引用权限元数据，伪造正文引用会被拒绝；用 `ingest-text` 回填 OCR 文本后，可以重新检索并给出有效引文。
- 契约变体：列表、字典、`fields`、JSON Schema、嵌套 questions、通配符材料路径、未知字段由 Agent 填值等写法均通过。

#### 3.2 亮点是什么？

- **回答能真正回到原文。** 以合成 demo 的 Q1 为例：旧版 `protocol_v1.md` 写的是 96 孔，新版 `protocol_v2.md` 写的是 144 孔；本 Skill 的自动答案是 144，并给出 `protocol_v2.md` 的段落、行号、SHA-256 和原句，而不是只给一个数字。
- **遇到矛盾不擅自裁决。** Q3 中 `validation_a.md` 说 73.5%，`validation_b.md` 说 68.0%；本 Skill 把状态标为 `conflicting_evidence`，把两条原句和各自位置都列出来，让用户或研究人员决定，而不是悄悄选一个。
- **没有依据就明确说没有。** Q4 问 2025 年重复实验的 p 值，资料库里没有任何文件提到它；本 Skill 返回 `not_found`，并在 `missing_evidence` 中说明缺少覆盖 2025/replication/p-value 的来源，不生成假引文。
- **引文能被独立检查。** 本 Skill 不只是生成引用，`finalize` 会重新回查原文，`check_result_contract.py` 会再独立检查一遍；把引文改假会被拒绝，这一点在本地测试中实际验证过。
- **出错或读不了时留下记录。** 空文件、损坏文件、权限受限文件、旧目录里的错误、OCR 回填都会写进操作日志或恢复日志，不让用户误以为全部处理成功。

#### 3.3 遗憾是什么？

1. **官方得分还有提升空间。** Attempt 167473 得分 68.6667/100（`partial`）。作者能看到的是总分和一句摘要，看不到官方 3 个案例的逐案产物、分项得分和具体扣分点，所以下一版主要靠本地自查来改进。
2. **v1.0.0 有一个已确认的输出缺陷。** 如果 Agent 不额外写 `answers.json`，最终 `result.json` 里的 `searches` 列表会被空列表覆盖：实际上 `start` 时脚本已经在内部生成了每个问题的检索记录，但 `finalize` 的默认分支把这个字段清空了。该问题已在后续开发版修复（修复后 `searches` 能输出 8 条查询及命中），但它**不包含在 Attempt 167473 的评分版本中**，所以本次成绩不能算上这个修复。
3. **v1.0.0 没有列出两个版本具体改了哪些段落。** 它能识别版本组、哪个是现行版、谁替代谁，也会保存版本说明的原句，但没有输出「v1 到 v2 哪句话从 96 改成了 144」这种逐段差异。后续开发版补充了段落级差异，但同样没有计入本次评分。
4. **没有拿到基础 Agent 的裸跑数据，也没有真实用户反馈。** 本地合成消融只能说明机制有用，不能代替平台统一的「基础 Agent vs 加载 Skill」对照；目前也没有真实课题组长期使用后的反馈。
5. **部分环境相关能力没有在 Linux 上端到端验证。** 作者开发机是 Windows，Linux 下的 `chmod` 权限目录、Linux OCR 工具链没有完整跑过端到端流程；这些部分只做了代码检查、路径边界单元测试和 OCR 文本回填测试。
6. **早前的失败提交不是成绩。** Attempt 163012 因评测平台 Harbor 返回 `JudgeUnavailable` 而得到 `evaluation_error`（`score_is_final=false`），属于平台评测服务不可用，不是本作品被拒或得 0 分；之后提交的 Attempt 167473 才获得有效评分。

---

## 第二部分｜Nice to Have（鼓励提供）

### 四、行业研究与见贤思齐

我没有做过系统的商业产品横向实测，因此不在材料里引用未经核验的行业数据。方法上，本作品借用了三个常见原则：检索时按关键词稀有度给段落打分（常用算法 BM25）、每条结论保留可回查的来源和原句、用文件内容哈希而不是文件名来判断重复。我的改进是把这三件事组合成一个只依赖 Python 标准库、能在 900 秒预算内跑完、并且会如实报告缺证和冲突的 Skill。

### 五、开发心得与失败尝试

- **踩过的坑 1：把脚本摘要当成了原文。** 一开始，我把脚本生成的重复组、版本组、权限摘要和原文段落混在一起检索，结果答案引用了脚本摘要，却看不出它不是原文。后来我把脚本生成的记录单独标为 `derived_*`，引用时注明 `metadata_only`，原文段落保留原页码/段落/行号。
- **踩过的坑 2：OCR 回填后，旧草稿引用了已经不存在的文本。** 回填 OCR 文本后，脚本生成的摘要会变化，之前自动生成的草稿还引用旧句子，`finalize` 就报引文无效。后来改成回填后刷新草稿，并且只在 `result.json` 确实比分析文件更新时才把里面的手工修改当成 Agent 的改动。
- **踩过的坑 3：太相信 Agent 自己写的页码和版本。** 早期 `finalize` 只补缺失的定位，不检查 Agent 写的是否正确，结果错误页码会被保留。后来改为以实际匹配到的段落和文件清单为准重算，并把 Agent 原值留在 `supplied_*` 字段里备查。
- **踩过的坑 4：JSON Schema 的元字段被当成输出字段。** 当题目用 JSON Schema 写 `output_contract` 时，脚本曾把 `type`、`title` 这些描述性字段当成必须输出内容，导致结果白白缺字段。现在已经过滤掉这些元字段，只检查真正的输出字段。
- **踩过的坑 5：测试文件扩展名带来合规风险。** 开发时用过内容为文本、扩展名为 `.docx` 的损坏文件做测试，但提交规则不允许二进制文档类扩展名；最后把这个文件从提交包移除，只保留纯文本 fixture。
- **踩过的坑 6：`searches` 空列表覆盖。** 在整理提交材料时复核发现，无 `answers.json` 的默认分支把 `searches` 写成了空列表，遮住了已经生成的检索结果。后续开发版已修复并验证，但已评分的 Attempt 167473 仍包含这个问题。

### 六、真实用户反馈

暂无。目前只有作者本地合成测试和平台自动评测结果；欢迎评审和真实课题组试用后反馈。

---

## 附录：提交附件、复现方式与版本对应

- **参评 GitHub Tag**：`attempt-167473`  
  https://github.com/XwDun/versioned-research-library-qa/tree/attempt-167473
- **对应代码 commit**：`86be765`。Tag 上的 Skill 文件与 Attempt 167473 提交包一致；另外附有本说明、`README.md` 和 `test-artifacts/`（由 v1.0.0 脚本实际生成的合成测试产物，全部标明为合成示意）。
- **附件 Skill 压缩包**：`versioned-research-library-qa-attempt-167473.zip`，包含 27 个文件，与 Attempt 167473 提交包一致。
- **复现命令**：

```bash
python3 scripts/kb_repair.py start \
  --case assets/minimal-demo/case.json --root assets/minimal-demo \
  --work /tmp/kb-demo-work --out /tmp/kb-demo-out
python3 scripts/kb_repair.py finalize \
  --case assets/minimal-demo/case.json --work /tmp/kb-demo-work --out /tmp/kb-demo-out
python3 scripts/check_result_contract.py \
  --case assets/minimal-demo/case.json --result /tmp/kb-demo-out/result.json --check-files
```

**版本声明**：官方 68.6667/100 只对应 Attempt 167473（v1.0.0，commit 86be765）。后续开发版修复了 `searches` 空列表问题并增加了版本段落差异，但这些改动尚未获得官方评分，不计入本次成绩。