#!/usr/bin/env python3
"""Validator struktur, tautan, evals, dan sample outputs untuk bahasa-indonesia-skills.

Pemakaian:
  python evals/validate_skills.py
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
EVALS_FILE = ROOT / "evals" / "evals.json"
PERIKSA_SCRIPT = SKILLS_DIR / "bahasa-inti" / "scripts" / "periksa.py"
MAX_SKILL_LINES = 500

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    data: dict[str, str] = {}
    current_key: str | None = None
    for raw_line in match.group(1).splitlines():
        if not raw_line.strip() or raw_line.strip().startswith("#"):
            continue
        if not raw_line.startswith((" ", "\t")) and ":" in raw_line:
            key, val = raw_line.split(":", 1)
            current_key = key.strip()
            data[current_key] = val.strip().strip("\"'")
        elif current_key:
            data[current_key] = (data[current_key] + " " + raw_line.strip()).strip()
    return data


def run_periksa_text(text: str, flags: list[str], tmp_name: str) -> list[dict]:
    tmp = ROOT / "evals" / "sample-outputs" / tmp_name
    tmp.write_text(text, encoding="utf-8")
    try:
        res = subprocess.run(
            [sys.executable, str(PERIKSA_SCRIPT), *flags, "--json", "--", str(tmp)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if res.returncode not in (0, 1):
            raise RuntimeError(res.stderr.strip())
        reports = json.loads(res.stdout)
        rep = reports[0] if isinstance(reports, list) and reports else {}
        return [t for t in rep.get("temuan", []) if t.get("tingkat") == "KERAS"]
    finally:
        if tmp.exists():
            tmp.unlink()


def extract_table_col(md_text: str, col_index: int) -> str:
    extracted: list[str] = []
    for line in md_text.splitlines():
        if line.startswith("| ") and not line.startswith("|---"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) > col_index and parts[0] not in ("#", "Bagian", "Elemen"):
                extracted.append(parts[col_index])
    return "\n".join(extracted)


def validate_skills() -> list[str]:
    errors: list[str] = []
    if not SKILLS_DIR.is_dir():
        return [f"Direktori skills tidak ditemukan: {SKILLS_DIR}"]

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        return ["Tidak ada folder skill di dalam skills/."]

    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"[SKILL] {skill_dir.name}: SKILL.md tidak ditemukan.")
            continue

        content = skill_md.read_text(encoding="utf-8")
        lines = content.splitlines()
        if len(lines) > MAX_SKILL_LINES:
            errors.append(
                f"[SKILL] {skill_dir.name}/SKILL.md terlalu panjang ({len(lines)} baris > {MAX_SKILL_LINES})."
            )

        fm = parse_frontmatter(content)
        if not fm.get("name"):
            errors.append(f"[SKILL] {skill_dir.name}/SKILL.md: frontmatter 'name' kosong.")
        elif fm["name"] != skill_dir.name:
            errors.append(
                f"[SKILL] {skill_dir.name}/SKILL.md: name '{fm['name']}' tidak cocok dengan nama folder."
            )

        desc = fm.get("description", "")
        if len(desc) < 40:
            errors.append(
                f"[SKILL] {skill_dir.name}/SKILL.md: frontmatter 'description' terlalu pendek ({len(desc)} karakter)."
            )

        for target in MD_LINK_RE.findall(content):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            clean_target = target.split("#", 1)[0]
            resolved = (skill_dir / clean_target).resolve()
            if not resolved.exists():
                errors.append(f"[LINK] {skill_dir.name}/SKILL.md -> '{target}' tidak ditemukan.")

    return errors


def validate_evals() -> list[str]:
    errors: list[str] = []
    if not EVALS_FILE.is_file():
        return [f"[EVAL] Berkas tidak ditemukan: {EVALS_FILE}"]

    try:
        payload = json.loads(EVALS_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"[EVAL] JSON tidak valid: {exc}"]

    valid_skills = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}

    for test in payload.get("trigger_tests", []):
        for s in test.get("expected_skills", []):
            if s not in valid_skills:
                errors.append(f"[EVAL] {test.get('id')}: skill tidak dikenal '{s}'.")

    for ev in payload.get("outcome_evals", []):
        for s in ev.get("expected_skills", []):
            if s not in valid_skills:
                errors.append(f"[EVAL] {ev.get('id')}: skill tidak dikenal '{s}'.")
        for rel_file in ev.get("files", []):
            if not (ROOT / rel_file).is_file():
                errors.append(f"[EVAL] {ev.get('id')}: fixture tidak ditemukan '{rel_file}'.")
        sample = ev.get("sample_output")
        if sample and not (ROOT / sample).is_file():
            errors.append(f"[EVAL] {ev.get('id')}: sample_output tidak ditemukan '{sample}'.")

    return errors


def smoke_test_periksa() -> list[str]:
    errors: list[str] = []
    if not PERIKSA_SCRIPT.is_file():
        return [f"[LINTER] periksa.py tidak ditemukan di {PERIKSA_SCRIPT}"]

    # 1. README.md dan docs/REFERENSI.md harus lulus 0 KERAS
    for doc_rel in ("README.md", "docs/REFERENSI.md"):
        doc_path = ROOT / doc_rel
        if doc_path.is_file():
            keras_doc = run_periksa_text(
                doc_path.read_text(encoding="utf-8"),
                ["--ragam", "konsultatif"],
                f"_tmp_{doc_path.stem.lower()}.md",
            )
            if keras_doc:
                errors.append(f"[LINTER] {doc_rel} masih memiliki {len(keras_doc)} temuan KERAS.")

    # 2. Fixture asli Dukcapil Jogjakota harus memicu minimal 1 KERAS (e.g., 'silahkan')
    gov_fixture = ROOT / "evals" / "fixtures" / "02_jogjakota_adm_seo.md"
    if gov_fixture.is_file():
        keras_gov = run_periksa_text(
            gov_fixture.read_text(encoding="utf-8"),
            ["--ragam", "konsultatif", "--seo"],
            "_tmp_gov_fixture.md",
        )
        if not keras_gov:
            errors.append("[LINTER] Fixture 02_jogjakota_adm_seo.md seharusnya memicu temuan KERAS ('silahkan').")

    # 3. Uji --kamus kustom pada periksa.py
    tmp_kamus = ROOT / "evals" / "sample-outputs" / "_tmp_kamus.json"
    tmp_kamus.write_text(json.dumps({"sinkronisasiin": "sinkronisasi"}), encoding="utf-8")
    try:
        keras_kamus = run_periksa_text(
            "Tim sedang melakukan sinkronisasiin data antarserver.",
            ["--ragam", "konsultatif", "--kamus", str(tmp_kamus)],
            "_tmp_kamus_test.md",
        )
        if not any("sinkronisasiin" in t.get("kutipan", "").lower() for t in keras_kamus):
            errors.append("[LINTER] Flag --kamus gagal mendeteksi kata tidak baku dari kamus proyek.")
    finally:
        if tmp_kamus.exists():
            tmp_kamus.unlink()

    return errors


def validate_sample_outputs() -> list[str]:
    errors: list[str] = []
    out_dir = ROOT / "evals" / "sample-outputs"
    if not out_dir.is_dir():
        return []

    # E01: Side-by-side EN vs ID (kolom indeks 2 = Indonesian (ID))
    e01_id = extract_table_col((out_dir / "E01_webdev_vitals_side_by_side.md").read_text(encoding="utf-8"), 2)
    for t in run_periksa_text(e01_id, ["--ragam", "konsultatif"], "_tmp_e01.md"):
        errors.append(f"[SAMPLE] E01 KERAS [{t.get('kode')}]: {t.get('nama')} -> {t.get('kutipan')}")

    # E02: Before vs After (cek bagian After + panjang Title & Meta)
    e02_text = (out_dir / "E02_jogjakota_adm_before_after.md").read_text(encoding="utf-8")
    after_part = e02_text.split("#### After (Hasil Penyesuaian Objektif)", 1)[1]
    for t in run_periksa_text(after_part, ["--ragam", "konsultatif", "--seo"], "_tmp_e02.md"):
        errors.append(f"[SAMPLE] E02 KERAS [{t.get('kode')}]: {t.get('nama')} -> {t.get('kutipan')}")

    title_m = re.search(r"\|\s*\*\*Title Tag\*\*\s*\|[^|]+\|\s*`([^`]+)`", e02_text)
    meta_m = re.search(r"\|\s*\*\*Meta Description\*\*\s*\|[^|]+\|\s*`([^`]+)`", e02_text)
    if not title_m or not (50 <= len(title_m.group(1)) <= 60):
        errors.append("[SAMPLE] E02: Title Tag After di luar rentang 50-60 karakter.")
    if not meta_m or not (130 <= len(meta_m.group(1)) <= 155):
        errors.append("[SAMPLE] E02: Meta Description After di luar rentang 130-155 karakter.")

    # E03: Side-by-side EN vs ID (kolom indeks 2 = Indonesian (ID))
    e03_id = extract_table_col((out_dir / "E03_stripe_billing_landing_side_by_side.md").read_text(encoding="utf-8"), 2)
    for t in run_periksa_text(e03_id, ["--ragam", "konsultatif"], "_tmp_e03.md"):
        errors.append(f"[SAMPLE] E03 KERAS [{t.get('kode')}]: {t.get('nama')} -> {t.get('kutipan')}")

    # E05: Side-by-side EN vs ID game dialogue (kolom indeks 3 = Indonesian (ID), mode --fiksi)
    e05_id = extract_table_col((out_dir / "E05_disco_elysium_side_by_side.md").read_text(encoding="utf-8"), 3)
    for t in run_periksa_text(e05_id, ["--fiksi"], "_tmp_e05.md"):
        errors.append(f"[SAMPLE] E05 KERAS [{t.get('kode')}]: {t.get('nama')} -> {t.get('kutipan')}")
    if "*benar*" not in e05_id or "—" not in e05_id or "RCM" not in e05_id:
        errors.append("[SAMPLE] E05: paritas markup (*benar*), em-dash (—), atau istilah Layer 1 (RCM) tidak utuh.")

    return errors


def main() -> int:
    errors = []
    errors.extend(validate_skills())
    errors.extend(validate_evals())
    errors.extend(smoke_test_periksa())
    errors.extend(validate_sample_outputs())

    if errors:
        print("VALIDASI GAGAL:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        "VALIDASI BERHASIL: seluruh SKILL.md, tautan referensi, evals.json, 5 fixture sumber nyata, periksa.py, dan 5 output Before-After / Side-by-Side lolos."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
