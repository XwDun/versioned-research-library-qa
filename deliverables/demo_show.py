#!/usr/bin/env python3
"""Presentation helper: turn a kb_repair result.json into a one-screen view."""
import json
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
from pathlib import Path


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def show_inventory(result):
    docs = result.get("inventory", {}).get("documents", [])
    print("=" * 72)
    print(f"输入资料库扫描结果：{len(docs)} 个文件")
    print("=" * 72)
    for d in docs:
        status = d.get("status", "")
        note = []
        if d.get("duplicate_of"):
            note.append(f"重复副本 -> {d.get('duplicate_of')}")
        if d.get("version_label"):
            note.append(f"{d.get('version_label')} / {d.get('version_status')}")
        if d.get("role") in ("metadata_register", "index_or_register", "administrative_note"):
            note.append(d.get("role"))
        if status != "ok":
            note.append(f"跳过/异常: {status}")
        print(f"  {d.get('doc_id')}  {d.get('rel_path'):45s} {d.get('size_bytes', 0):>6} B  {'; '.join(note)}")
    print("-" * 72)
    print(f"可读正常：{result.get('summary', {}).get('readable_documents')} 个；异常/跳过：{result.get('summary', {}).get('restricted_or_unreadable')} 个")
    dups = result.get("duplicates") or []
    print(f"重复组：{len(dups)} 个" + ("；" + "；".join(f"{g.get('group_id')}: {g.get('canonical_doc_id')} 为基准（{g.get('kind')}）" for g in dups) if dups else ""))
    edges = (result.get("versions") or {}).get("edges") or []
    print(f"版本替代关系：{len(edges)} 条" + ("；" + "；".join(f"{e.get('from')} 替代 {e.get('to')}（{'显式证据' if e.get('explicit') else '推断'}）" for e in edges) if edges else ""))
    audit = (result.get("recovery") or {}).get("existing_index_audit") or {}
    issues = audit.get("issues") or []
    print(f"旧目录/索引审计：发现 {len(issues)} 项问题（已有原文件备份，检索索引已重建）")
    for issue in issues[:5]:
        detail = issue.get("detail")
        if isinstance(detail, list):
            detail_s = f"{len(detail)} 项"
        elif isinstance(detail, dict):
            detail_s = str(detail)[:80]
        else:
            detail_s = str(detail)[:80]
        print(f"  - {issue.get('source')}: {issue.get('kind')}（{detail_s}）")
    print("=" * 72)


def short_answer(a):
    txt = (a.get("answer") or "").strip()
    if not txt:
        return "（无回答文本）"
    flat = " ".join(txt.replace("\n", " ").split())
    if len(flat) <= 220:
        return flat
    cut = flat[:200].rstrip()
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut + " ..."


def show_result(result):
    print("=" * 72)
    print("最终结果（result.json）：每个问题都有状态、答案和可回查的证据")
    print("=" * 72)
    wanted = ["Q1", "Q2", "Q3", "Q4"]
    by_id = {str(a.get("id")): a for a in result.get("answers", [])}
    picked = [by_id[i] for i in wanted if i in by_id] or result.get("answers", [])[:4]
    for a in picked:
        print(f"\n[{a.get('id')}] {a.get('question', '')}")
        status = a.get("status", "")
        zh = {
            "answered": "已回答（有现行版本原文支持）",
            "conflicting_evidence": "证据冲突（两边原文都保留，不替用户裁决）",
            "not_found": "找不到依据（不编造答案）",
            "insufficient_evidence": "证据不足",
            "answered_with_version_caveat": "只有旧版/草稿支持（已提醒）",
            "permission_denied": "权限受限（不绕过）",
            "unreadable": "文件不可读",
        }.get(status, status)
        print(f"  状态：{status} - {zh}")
        print(f"  回答：{short_answer(a)}")
        cits = a.get("citations") or []
        if cits:
            for i, c in enumerate(cits[:2], 1):
                loc = c.get("locator") or c.get("path") or ""
                quote = " ".join(str(c.get("quote") or "").split())[:160]
                ver = f"{c.get('version') or 'unversioned'} / {c.get('version_status') or ''}".strip()
                print(f"  证据{i}：{c.get('path')} | {ver} | {loc}")
                print(f"         原文：{quote}")
                print(f"         校验：verified={c.get('verified')} | sha256={str(c.get('sha256') or '')[:16]}…")
        else:
            miss = a.get("missing_evidence") or a.get("reason") or []
            if isinstance(miss, list):
                miss = "; ".join(str(x) for x in miss)
            print(f"  缺失：{miss or '未说明'}")
            print("  引文：无（没有编造引用）")
    summary = result.get("summary") or {}
    print("\n" + "-" * 72)
    print(f"总计：{summary.get('documents')} 个文件 | {summary.get('questions')} 个问题 | 有效引文 {summary.get('citations_valid')} 条 | 无效引文 {summary.get('citations_invalid')} 条")
    print(f"重复组 {summary.get('duplicate_groups')} 个 | 版本组 {summary.get('version_groups')} 个 | 版本边 {summary.get('version_edges')} 条 | 冲突 {summary.get('conflicts')} 个")
    checks = result.get("checks") or {}
    sc = checks.get("self_check") or {}
    print(f"独立检查 self_check：ok={sc.get('ok')} | errors={sc.get('errors')} | warnings={sc.get('warnings')}")
    cov = result.get("contract_coverage") or {}
    print(f"契约字段：{', '.join(cov.get('contract_keys') or [])}")
    print(f"缺失字段：{cov.get('missing') or '无'}")
    print("=" * 72)


def main():
    if len(sys.argv) < 3:
        print("usage: demo_show.py inventory <result.json> | result <result.json>")
        return 2
    mode, path = sys.argv[1], sys.argv[2]
    result = load(path)
    if mode == "inventory":
        show_inventory(result)
    elif mode == "result":
        show_result(result)
    else:
        print("unknown mode:", mode)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())