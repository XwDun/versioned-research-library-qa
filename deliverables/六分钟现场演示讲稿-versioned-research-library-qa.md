# 6 分钟现场演示讲稿｜versioned-research-library-qa

- **演示对象**：versioned-research-library-qa（官方 Attempt 167473，v1.0.0）
- **演示目标**：让听众看到「输入文件 → 现场跑命令 → 屏幕上一目了然的清单、回答、引用、冲突和检查结果」
- **原则**：不讲代码、不讲算法、不讲内部实现。听众只需要看懂：资料库里有什么问题、我敲了什么命令、屏幕上出现了什么结果。
- **准备**：终端停在项目根目录 `科研2`；已确认 Python 可用；`deliverables/demo_show.py` 负责把结果压成一屏可读的表格。

---

## 一、现场演示要敲的命令（按顺序）

```bash
# 1. 清理上次演示产物（可选）
rm -rf demo_work demo_out

# 2. 一条命令扫描并建立清单、索引和草稿
python3 submission/scripts/kb_repair.py start \
  --case submission/assets/minimal-demo/case.json \
  --root submission/assets/minimal-demo \
  --work demo_work --out demo_out

# 3. 一条命令生成最终结果并逐条核验引文
python3 submission/scripts/kb_repair.py finalize \
  --case submission/assets/minimal-demo/case.json \
  --work demo_work --out demo_out

# 4. 一屏看盘点结果
python3 deliverables/demo_show.py inventory demo_out/result.json

# 5. 一屏看问答结果
python3 deliverables/demo_show.py result demo_out/result.json

# 6. 独立检查：契约字段、引文、产物文件
python3 submission/scripts/check_result_contract.py \
  --case submission/assets/minimal-demo/case.json \
  --result demo_out/result.json --check-files
```

> 现场提示：如果投影终端字体较小，可把字号调大，只展示第 4、5、6 步输出。第 2、3 步运行很快，屏幕会显示命令执行完成。

---

## 二、6 分钟讲稿（跟着时间讲）

### 0:00–0:40 先看输入：一个故意做乱的资料库

[屏幕：打开 `submission/assets/minimal-demo/library/` 文件列表]

**讲稿：**
大家先看这个文件夹，这里只有 9 个文件，但它是一个很典型的乱资料库：有一份旧版实验方案 `protocol_v1.md`，写样本量 96 孔；一份新版 `protocol_v2.md`，写 144 孔；一个内容和新版完全一样的副本 `protocol_v2_copy.md`；一份说明谁替代谁的 `version_notes.md`；一份登记表 `metadata.csv`；两份验证记录，一份写产率 73.5%，另一份写 68.0%；一份有错的旧目录 `catalog.json`；还有一个空文件 `empty.txt`。

我不讲代码，直接现场跑两条命令，看它能不能把这些问题整理清楚并回答提问。

### 0:40–1:30 第一步：运行 `start`，看清单

[屏幕：敲第 2 步 `start` 命令，回车；命令完成后敲第 4 步 `demo_show.py inventory`]

**讲稿：**
我先运行 `start`。大家看屏幕上这一屏：

- 9 个文件全部列出来了，每个文件的类型、大小和状态都在；
- 8 个文件正常，1 个空文件被标成异常并跳过；
- 它发现了一个重复组：`protocol_v2_copy.md` 和 `protocol_v2.md` 内容完全一样，副本指向正式文件；
- 它发现了一条版本替代关系：D006 替代 D005，而且有明确的原文依据；
- 旧目录 `catalog.json` 被查出 4 项问题，包括哈希写错、引用不存在的文件、漏登记文件；原目录已经备份，检索索引已经重新建立。

这一步没有改原始资料，只是扫描、整理、记录。

### 1:30–2:20 第二步：运行 `finalize`，生成最终结果

[屏幕：敲第 3 步 `finalize` 命令，回车；命令完成后敲第 5 步 `demo_show.py result`]

**讲稿：**
接着运行 `finalize`。这一步会把草稿变成最终结果，并且把每条回答重新拿回原文核对。现在屏幕上出现的就是最终结果的前四个问题。我们一条一条看。

### 2:20–4:50 看结果：四种情况一目了然

[屏幕：指向 Q1 区域]

**Q1：现行方案的主实验样本量是多少？**
大家看：状态是 `answered`，回答是 144 wells。下面证据写得很清楚：文件是 `protocol_v2.md`，版本 v2、状态 current，定位到第 3 段第 11 行，原文句子就是 `The main assay uses a sample size of 144 wells.`，校验结果是 verified=True，还带 SHA-256。它引的是新版 144，没有把旧版的 96 拿出来。

[屏幕：指向 Q2 区域]

**Q2：哪个是现行方案，它替代了哪个旧版本？**
它回答现行版是 `protocol_v2.md`，替代 `protocol_v1.md`；证据第一条直接引用了 `version_notes.md` 里的原句。旁边的版本组说明还注明 `protocol_v2_copy.md` 是副本，不是另一个版本。

[屏幕：指向 Q3 区域]

**Q3：验证队列测得的产率是多少？**
这里出现的是 `conflicting_evidence`，也就是证据冲突。它把两边都摆出来：`validation_a.md` 写 73.5%，`validation_b.md` 写 68.0%，两条证据都逐字核对通过。它没有替用户选一个，也没有取平均。

[屏幕：指向 Q4 区域]

**Q4：2025 年重复实验的 p 值是多少？**
资料里没有这个信息，所以状态是 `not_found`。回答为空，下面写明缺少覆盖这个问题的来源文件，引文是无。它没有编一个数字出来。

### 4:50–5:30 第三步：独立检查，确认结果可交付

[屏幕：敲第 6 步 `check_result_contract.py` 命令，显示 `contract check: PASS`]

**讲稿：**
最后运行独立检查脚本。屏幕显示 `contract check: PASS`，错误 0、警告 0；9 个文件、8 个问题、13 条引文全部有效、0 条无效。结果文件里题目要求的 8 个字段也都在：清单、元数据、版本、重复、权限、答案、操作记录、不确定性。

`demo_out` 目录里除了 `result.json`，还有清单、元数据 CSV、版本图、权限、证据索引、操作日志和恢复日志。换句话说，别人拿到这个目录，可以按里面的文件名、哈希和段落位置回到原文核对。

### 5:30–6:00 官方结果与收尾

[屏幕：可切到 GitHub tag `attempt-167473` 或留在 `result.json`]

**讲稿：**
官方评测方面，Attempt 167473 的最终得分是 68.6667 分，满分 100，状态是 scored、final，结果是 partial，trace_factor 是 1.0。平台给我们的反馈是流程完整、扎实，但还可以更严谨。

刚才这一整套演示就是：9 个问题文件放进去，运行两条命令，屏幕上直接看到清单、带原文的答案、版本关系、冲突、缺证和独立检查结果。完整的 Skill、评审说明和这次演示的合成实测材料都在 GitHub tag `attempt-167473`。我的演示就到这里，谢谢大家。

---

## 三、屏幕上会实际出现的关键内容（供你提前熟悉）

### `inventory` 一屏

- 9 个文件全部列出；`D003 library/empty.txt` 0 B，标为 empty 跳过
- `D001 library/archive/protocol_v2_copy.md` 标为「重复副本 -> D006; v2 / current」
- `D006 library/protocol_v2.md` 标为「v2 / current」
- 可读正常 8 个、异常跳过 1 个
- 重复组 1 个：DUP001，D006 为基准（exact_hash）
- 版本替代关系 1 条：D006 替代 D005（显式证据）
- 旧目录/索引审计：发现 4 项问题（catalog.json 悬挂引用 1 项、哈希不符 1 项、漏登记 5 项；metadata.csv 漏登记 5 项）

### `result` 一屏（前四问）

- Q1：`answered`；回答 `The main assay uses a sample size of 144 wells. [C1]`；证据 `library/protocol_v2.md`，v2/current，`Assay Protocol v2.0 > 1. Sample preparation ¶3 L11`；原文逐字一致；`verified=True`；带 SHA-256
- Q2：`answered`；现行版 `protocol_v2.md`，替代 `protocol_v1.md`；证据来自 `version_notes.md` 的原文
- Q3：`conflicting_evidence`；`validation_a.md` 写 73.5%，`validation_b.md` 写 68.0%，两条都保留并校验通过
- Q4：`not_found`；缺失 2025 replication p-value 的来源；无引文、不编造
- 底部汇总：9 个文件、8 个问题、13 条有效引文、0 条无效引文；重复组 1、版本组 1、版本边 1、冲突 1；self_check ok=True；8 个契约字段无缺失

### 独立检查输出

```text
contract check: PASS | errors=0 warnings=0
stats: documents=9 citations={'total': 13, 'valid': 13, 'invalid': 0, 'missing_cite_claims': 0, 'answers': 8}
```

---

## 四、演示前 30 秒检查

1. 终端进入项目根目录，确认 `python3 --version` 可用。
2. 确认 `deliverables/demo_show.py`、`submission/assets/minimal-demo/` 存在。
3. 可以提前执行一次第 2、3 步生成 `demo_out`，现场再重新执行；如果现场时间紧，第 2、3 步很快，也可以只展示第 4、5、6 步。
4. 备用方案：如果现场命令因环境问题跑不起来，直接运行以下命令展示已生成的 v1.0.0 合成结果：

```bash
python3 deliverables/demo_show.py inventory _v167473_out/result.json
python3 deliverables/demo_show.py result _v167473_out/result.json
```

## 五、可能被问到的问题（一句话回答）

- **问：这 9 个文件是真的吗？**  
  答：这是本作品自带的合成演示资料，内容全部虚构；官方固定案例输入由平台评测时注入，本作品不附带其原始副本。
- **问：为什么 68.6667 分？**  
  答：这是官方 Attempt 167473 的最终分数，状态是 partial；官方只公开总分和摘要，分项与逐案反馈没有公开给作者。
- **问：这些引用真的能打开原文核对吗？**  
  答：可以。每条引用都有相对路径、版本、段落/行号和原句；`finalize` 已逐字核对，独立检查脚本再检查了一遍。
- **问：遇到不可读文件、扫描件怎么办？**  
  答：不可读文件会被记录并跳过，不会绕过权限读；扫描件可用外部 OCR 得到文字后回填，本作品支持重新检索并标注为 OCR 文本。
- **问：代码和算法是什么？**  
  答：本次演示不需要关注实现细节；只要看输入、命令和输出结果即可，完整 Skill 文件在 GitHub tag `attempt-167473`。