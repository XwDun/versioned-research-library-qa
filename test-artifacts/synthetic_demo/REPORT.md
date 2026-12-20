# Research Library QA Report - demo-case-01

- **Status**: `success_with_warnings` - Completed with documented warnings: 1 skipped/restricted, 0 failed, 9 uncertainty item(s), 1 conflict(s).
- **Library digest**: `c1b37c247985e46401ed27b87361642ae1e1c2bce36b408cc90be9784951594c`
- **Documents**: 9 | readable: 9 | restricted: 0

## 1. Inventory

| doc_id | path | type | status | version | version_status | SHA-256 (12) | bytes |
|---|---|---|---|---|---|---|---|
| D001 | `library/archive/protocol_v2_copy.md` | markdown | ok | v2 | current | `bae5d34a97ce` | 245 |
| D002 | `library/catalog.json` | json | ok | - | reference | `55db090be866` | 244 |
| D003 | `library/empty.txt` | text | empty | unversioned | unknown | `e3b0c44298fc` | 0 |
| D004 | `library/metadata.csv` | csv | ok | - | reference | `3e09f4ee5ed5` | 253 |
| D005 | `library/protocol_v1.md` | markdown | ok | v1 | superseded | `b740a616e021` | 247 |
| D006 | `library/protocol_v2.md` | markdown | ok | v2 | current | `bae5d34a97ce` | 245 |
| D007 | `library/validation_a.md` | markdown | ok | unversioned | current | `5c4f8f9dde44` | 112 |
| D008 | `library/validation_b.md` | markdown | ok | unversioned | current | `4169bd0c1cfc` | 112 |
| D009 | `library/version_notes.md` | markdown | ok | - | reference | `9c6fe0883edb` | 247 |

Directories: 3 (empty: 0)

## 2. Duplicates and aliases

- `DUP001` (exact_hash): D001 library/archive/protocol_v2_copy.md, D006 library/protocol_v2.md - byte-identical files (identical SHA-256)

## 3. Version relationships

- `VG001` current=D006: D005 v1 [superseded], D001 v2 [current], D006 v2 [current]
  - D006 supersedes D005 (explicit)

## 4. Permissions, failures and recovery

- No permission-restricted files detected.

## 5. Questions and evidence

### Q1 - answered (medium)
**Q**: What sample size is reported for the main assay in the current protocol?

**A**: The main assay uses a sample size of 144 wells. [C1]
- [C1] `library/protocol_v2.md` | library/protocol_v2.md :: Assay Protocol v2.0 > 1. Sample preparation ¶3 L11 | sha256 `bae5d34a97ce` - "The main assay uses a sample size of 144 wells."
- Missing evidence: query terms not matched in supporting passages: report, current, latest, active, effective

### Q2 - answered (medium)
**Q**: Which document is the current version of the assay protocol, and which earlier version does it supersede?

**A**: - The current version of the Assay Protocol is protocol_v2.md. [C1] Version group VG001 for title Assay Protocol: current document is library/protocol_v2.md (doc_id D006), member files are D005 library/protocol_v1.md [v1, superseded], D001 library/archive/protocol_v2_copy.md [v2, current, duplicate_of D006], D006 library/protocol_v2.md [v2, current], relationships are D006 supersedes D005 (explicit). [C2] Structured library record for file library/archive/protocol_v2_copy.md (doc_id D001): title Assay Protocol, version v2, version_status current, duplicate_of D006, sha256 bae5d34a97cea4dcaca89aa7af8dc13d865129d7d4b94c9493d9bdc6dbe5cdf1, size 245 bytes, file_type markdown, role document, permissions public_read, readable true, aliases protocol_v2_copy.md, protocol_v2_copy, Assay Protocol, protocol v2, Protocol v2 copy, library/protocol_v2.md, protocol_v1.md, protocol_v2.md. [C3]
- [C1] `library/version_notes.md` | library/version_notes.md :: Administrative Version Notes ¶2 L3 | sha256 `9c6fe0883edb` - "- The current version of the Assay Protocol is protocol_v2.md."
- [C2] `library/protocol_v2.md` | library/protocol_v2.md :: version group VG001 (derived from version notes/metadata/filename markers) | sha256 `bae5d34a97ce` - "Version group VG001 for title Assay Protocol: current document is library/protocol_v2.md (doc_id D006), member files are D005 library/protocol_v1.md [v1, superseded], D001 library/archive/protocol_v2_copy.md [v2, current, duplicate_of D006], D006 library/protocol_v2.md [v2, current], relationships are D006 supersedes D005 (explicit)."
- [C3] `library/archive/protocol_v2_copy.md` | library/archive/protocol_v2_copy.md :: structured library record (file metadata, hash, permission and version status, derived) | sha256 `bae5d34a97ce` - "Structured library record for file library/archive/protocol_v2_copy.md (doc_id D001): title Assay Protocol, version v2, version_status current, duplicate_of D006, sha256 bae5d34a97cea4dcaca89aa7af8dc13d865129d7d4b94c9493d9bdc6dbe5cdf1, size 245 bytes, file_type markdown, role document, permissions public_read, readable true, aliases protocol_v2_copy.md, protocol_v2_copy, Assay Protocol, protocol v2, Protocol v2 copy, library/protocol_v2.md, protocol_v1.md, protocol_v2.md."
- Missing evidence: query terms not matched in supporting passages: latest, active, effective, earlier

### Q3 - conflicting_evidence (low)
**Q**: What is the measured yield of compound X in the validation cohort?

**A**: Conflicting evidence found: (D007) The validation cohort measured the yield of compound X as 73.5%. vs (D008) The validation cohort measured the yield of compound X as 68.0%.
**Reason**: Two current/readable sources make similar statements with different numeric values.
- [C1] `library/validation_a.md` | library/validation_a.md :: Validation A ¶2 L3-4 | sha256 `5c4f8f9dde44` - "The validation cohort measured the yield of compound X as 73.5%."
- [C2] `library/validation_b.md` | library/validation_b.md :: Validation B ¶2 L3-4 | sha256 `4169bd0c1cfc` - "The validation cohort measured the yield of compound X as 68.0%."
- Missing evidence: authoritative resolution of conflicting values

### Q4 - not_found (low)
**Q**: What was the p-value for the 2025 replication study?

**A**: _No supported answer found._
**Reason**: No indexed, readable passage in the library supports this question.
- Missing evidence: source document(s) covering the question topic; unmatched query terms: value, 2025, replication, study

### Q5 - answered (high)
**Q**: Which files are listed as alias copies in the library metadata?

**A**: CSV/TSV columns: file | alias | version | status | access | owner | supersedes: archive/protocol_v2_copy.md,Protocol v2 copy,2.0,current,public,Demo Lab, [C1] - protocol_v2_copy.md is an alias copy for distribution only and must not be treated as a separate version. [C2] Alias group ALG001 links files D001 library/archive/protocol_v2_copy.md, D005 library/protocol_v1.md, D006 library/protocol_v2.md as aliases via normalized keys assay protocol, protocol, reason filenames/titles normalise to the same key after removing copy/version markers. [C3]
- [C1] `library/metadata.csv` | library/metadata.csv :: CSV/TSV columns: file | alias | version | status | access | owner | supersedes ¶4 L4 | sha256 `3e09f4ee5ed5` - "archive/protocol_v2_copy.md,Protocol v2 copy,2.0,current,public,Demo Lab,"
- [C2] `library/version_notes.md` | library/version_notes.md :: Administrative Version Notes ¶4 L5 | sha256 `9c6fe0883edb` - "- protocol_v2_copy.md is an alias copy for distribution only and must not be treated as a separate version."
- [C3] `library/archive/protocol_v2_copy.md` | library/archive/protocol_v2_copy.md :: alias group ALG001 (derived from normalized names/titles) | sha256 `bae5d34a97ce` - "Alias group ALG001 links files D001 library/archive/protocol_v2_copy.md, D005 library/protocol_v1.md, D006 library/protocol_v2.md as aliases via normalized keys assay protocol, protocol, reason filenames/titles normalise to the same key after removing copy/version markers."

### Q6 - answered (high)
**Q**: Which files are exact duplicates in the library?

**A**: Duplicate group DUP001 kind exact_hash contains files D001 library/archive/protocol_v2_copy.md, D006 library/protocol_v2.md: canonical document is library/protocol_v2.md (doc_id D006), shared sha256 bae5d34a97cea4dcaca89aa7af8dc13d865129d7d4b94c9493d9bdc6dbe5cdf1, similarity not applicable, reason byte-identical files (identical SHA-256). [C1]
- [C1] `library/protocol_v2.md` | library/protocol_v2.md :: duplicate group DUP001 (derived from SHA-256/content comparison) | sha256 `bae5d34a97ce` - "Duplicate group DUP001 kind exact_hash contains files D001 library/archive/protocol_v2_copy.md, D006 library/protocol_v2.md: canonical document is library/protocol_v2.md (doc_id D006), shared sha256 bae5d34a97cea4dcaca89aa7af8dc13d865129d7d4b94c9493d9bdc6dbe5cdf1, similarity not applicable, reason byte-identical files (identical SHA-256)."
- Missing evidence: query terms not matched in supporting passages: alia

### Q7 - answered (high)
**Q**: What are the permissions of files in the library?

**A**: Access and permissions summary for the library: 9 total files, 8 readable files, 1 restricted unreadable or abnormal files; permissions and access details for restricted or problematic files are D003 library/empty.txt [public_read, status empty]. [C1] Access record for file library/empty.txt (doc_id D003): status empty, permissions public_read, access_class public_read, mode 0o666, readable false, restricted true, reason file is empty (0 bytes), content not read or bypassed. [C2]
- [C1] `library/archive/protocol_v2_copy.md` | access and permissions summary for 9 files (derived) | sha256 `bae5d34a97ce` - "Access and permissions summary for the library: 9 total files, 8 readable files, 1 restricted unreadable or abnormal files; permissions and access details for restricted or problematic files are D003 library/empty.txt [public_read, status empty]."
- [C2] `library/empty.txt` | library/empty.txt :: structured library record (file metadata, hash, permission and version status, derived) | sha256 `e3b0c44298fc` - "Access record for file library/empty.txt (doc_id D003): status empty, permissions public_read, access_class public_read, mode 0o666, readable false, restricted true, reason file is empty (0 bytes), content not read or bypassed."

### Q8 - answered (high)
**Q**: How many files are in the inventory?

**A**: Library inventory summary: the library contains 9 total files, 8 readable files and 1 non-readable or abnormal files, files are D001 library/archive/protocol_v2_copy.md, D002 library/catalog.json, D003 library/empty.txt, D004 library/metadata.csv, D005 library/protocol_v1.md, D006 library/protocol_v2.md, D007 library/validation_a.md, D008 library/validation_b.md, D009 library/version_notes.md. [C1]
- [C1] `library/archive/protocol_v2_copy.md` | inventory summary for 9 files (derived) | sha256 `bae5d34a97ce` - "Library inventory summary: the library contains 9 total files, 8 readable files and 1 non-readable or abnormal files, files are D001 library/archive/protocol_v2_copy.md, D002 library/catalog.json, D003 library/empty.txt, D004 library/metadata.csv, D005 library/protocol_v1.md, D006 library/protocol_v2.md, D007 library/validation_a.md, D008 library/validation_b.md, D009 library/version_notes.md."

## 6. Uncertainty and conflicts

- inferred_current_version: No explicit administrative designation; selected highest version/date heuristically.
- inferred_current_version: No explicit administrative designation; selected highest version/date heuristically.
- document_empty: file is empty (0 bytes)
- inferred_version_status: version lifecycle inferred; see status_evidence
- inferred_version_status: version lifecycle inferred; see status_evidence
- answer_uncertainty: Query-term coverage is partial.
- answer_uncertainty: Query-term coverage is partial.
- answer_uncertainty: Two current/readable sources make similar statements with different numeric values.
- answer_uncertainty: No indexed, readable passage in the library supports this question.

## 7. Reproducibility

- Input root: `C:\Users\phrixa\Desktop\第六期\科研2\_v167473_snapshot\challenges\challenge-80dd5ddc\assets\minimal-demo`
- case.json SHA-256: `b828f89c45e504fa40f66600d74bdd19ea1893fed56644286a471999c45c6b0c`
- Search index: `C:\Users\phrixa\Desktop\第六期\科研2\_v167473_out\search_index.sqlite`
- Operations log: `C:\Users\phrixa\Desktop\第六期\科研2\_v167473_out\operations_log.jsonl`
- Recovery log: `C:\Users\phrixa\Desktop\第六期\科研2\_v167473_out\recovery_log.json`
- Result SHA-256 is recorded in `run_manifest.json` after self-check.
