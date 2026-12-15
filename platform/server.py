#!/usr/bin/env python3
"""Локальная учебная платформа DevOps Bootcamp (Теория -> Тренажёр -> Практика)."""

import html
import json
import mimetypes
import os
import re
import sqlite3
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

PLATFORM_DIR = Path(__file__).resolve().parent
REPO_ROOT = PLATFORM_DIR.parent
STATIC_DIR = PLATFORM_DIR / "static"
DB_PATH = PLATFORM_DIR / "progress.db"

sys.path.insert(0, str(PLATFORM_DIR))
from curriculum import LESSON_INDEX, MODULES  # noqa: E402


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS progress (
                slug TEXT PRIMARY KEY,
                theory_done INTEGER NOT NULL DEFAULT 0,
                quiz_done INTEGER NOT NULL DEFAULT 0,
                lab_done INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def get_all_progress() -> dict:
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT slug, theory_done, quiz_done, lab_done FROM progress"
        ).fetchall()
    return {
        r[0]: {"theory_done": bool(r[1]), "quiz_done": bool(r[2]), "lab_done": bool(r[3])}
        for r in rows
    }


def upsert_progress(slug: str, **fields):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT OR IGNORE INTO progress (slug) VALUES (?)", (slug,))
        for k, v in fields.items():
            if k in {"theory_done", "quiz_done", "lab_done"}:
                conn.execute(
                    f"UPDATE progress SET {k} = ?, updated_at = CURRENT_TIMESTAMP WHERE slug = ?",
                    (1 if v else 0, slug),
                )


def md_inline(text: str) -> str:
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) >= 2:
            out.append(f"<code>{html.escape(part[1:-1])}</code>")
        else:
            escaped = html.escape(part)
            escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
            escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
            escaped = re.sub(
                r"\[([^\]]+)\]\(([^)]+)\)",
                lambda m: f'<a href="{html.escape(m.group(2))}" target="_blank" rel="noopener">{m.group(1)}</a>',
                escaped,
            )
            out.append(escaped)
    return "".join(out)


def render_markdown(md_text: str) -> str:
    """Конвертер Markdown (включая <details>/<summary>) в HTML."""
    lines = md_text.replace("\r\n", "\n").split("\n")
    out = []
    in_code = False
    code_buf = []
    in_ul = False
    in_ol = False

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            close_lists()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                in_code = False
                out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
            continue

        if in_code:
            code_buf.append(line)
            continue

        if stripped in {"<details>", "</details>"} or stripped.startswith("<summary>"):
            close_lists()
            if stripped.startswith("<summary>") and stripped.endswith("</summary>"):
                inner = stripped[len("<summary>") : -len("</summary>")]
                out.append(f"<summary>{html.escape(inner)}</summary>")
            else:
                out.append(stripped)
            continue

        if not stripped:
            close_lists()
            continue

        if stripped == "---":
            close_lists()
            out.append("<hr/>")
            continue

        m_h = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if m_h:
            close_lists()
            lvl = len(m_h.group(1))
            out.append(f"<h{lvl}>{md_inline(m_h.group(2))}</h{lvl}>")
            continue

        if stripped.startswith("> "):
            close_lists()
            out.append(f"<blockquote>{md_inline(stripped[2:])}</blockquote>")
            continue

        m_ul = re.match(r"^[-*]\s+(.+)$", stripped)
        if m_ul:
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{md_inline(m_ul.group(1))}</li>")
            continue

        m_ol = re.match(r"^\d+\.\s+(.+)$", stripped)
        if m_ol:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{md_inline(m_ol.group(1))}</li>")
            continue

        close_lists()
        out.append(f"<p>{md_inline(stripped)}</p>")

    close_lists()
    if in_code:
        out.append("<pre><code>" + html.escape("\n".join(code_buf)) + "</code></pre>")
    return "\n".join(out)


def parse_practice_sections(readme_md: str, hints_md: str) -> dict:
    """Разбирает README.md и HINTS.md на введение, список отдельных задач и шпаргалку."""
    norm_readme = readme_md.replace("\r\n", "\n")
    norm_hints = hints_md.replace("\r\n", "\n")

    # Извлекаем блоки <details>...</details> из HINTS.md
    hint_blocks = re.findall(r"<details>.*?</details>", norm_hints, flags=re.DOTALL)
    parsed_hints = []
    for block in hint_blocks:
        m_sum = re.search(r"<summary>(.*?)</summary>", block, flags=re.DOTALL)
        sum_text = m_sum.group(1) if m_sum else ""
        nums = [int(n) for n in re.findall(r"\d+", sum_text)]
        parsed_hints.append((nums, block))

    # Находим секцию "## Задания"
    m_tasks = re.search(r"^##\s+Задания\s*$", norm_readme, flags=re.MULTILINE)
    if not m_tasks:
        return {
            "intro_html": render_markdown(norm_readme),
            "tasks": [],
            "extra_html": "",
        }

    intro_md = norm_readme[: m_tasks.start()].strip()
    rest_md = norm_readme[m_tasks.end() :].strip()

    # Отделяем возможный завершающий раздел "## ..." (например, шпаргалка)
    m_extra = re.search(r"^##\s+", rest_md, flags=re.MULTILINE)
    if m_extra:
        tasks_md = rest_md[: m_extra.start()].strip()
        extra_md = rest_md[m_extra.start() :].strip()
    else:
        tasks_md = rest_md
        extra_md = ""

    # Разбиваем задачи по заголовкам "### Задача N..." (или любому "### ")
    parts = re.split(r"(?m)(?=^###\s+)", tasks_md)
    tasks = []
    for idx, part in enumerate(parts, start=1):
        part = part.strip()
        if not part:
            continue
        lines = part.split("\n", 1)
        heading = lines[0].lstrip("#").strip()
        body_md = lines[1].strip() if len(lines) > 1 else ""
        # Убираем замыкающие '---'
        body_md = re.sub(r"\n---\s*$", "", body_md).strip()

        m_num = re.search(r"Задача\s+(\d+)", heading)
        task_num = int(m_num.group(1)) if m_num else idx

        matched_hints = [blk for nums, blk in parsed_hints if task_num in nums]
        tasks.append({
            "num": task_num,
            "tab_label": f"Задача {task_num}",
            "title": heading,
            "title_html": md_inline(heading),
            "body_html": render_markdown(body_md),
            "hints_html": render_markdown("\n\n".join(matched_hints)) if matched_hints else "",
        })

    return {
        "intro_html": render_markdown(intro_md),
        "tasks": tasks,
        "extra_html": render_markdown(extra_md) if extra_md else "",
    }


def run_shell(cmd: str, cwd: Path, timeout: int = 90) -> dict:
    try:
        proc = subprocess.run(
            ["bash", "-c", cmd],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout,
            env={**os.environ, "TERM": "xterm-256color"},
        )
        return {
            "ok": proc.returncode == 0,
            "exit_code": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "ok": False,
            "exit_code": 124,
            "stdout": exc.stdout.decode("utf-8", errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""),
            "stderr": f"Команда превысила таймаут {timeout}с.",
        }
    except Exception as exc:
        return {"ok": False, "exit_code": 1, "stdout": "", "stderr": str(exc)}


def get_compose_status(lab_path: Path) -> list:
    if not (lab_path / "docker-compose.yml").exists():
        return []
    res = run_shell("docker compose ps --format json", lab_path, timeout=10)
    if not res["ok"] or not res["stdout"].strip():
        return []
    items = []
    for line in res["stdout"].strip().splitlines():
        try:
            obj = json.loads(line)
            items.append({
                "service": obj.get("Service") or obj.get("Name"),
                "state": obj.get("State", ""),
                "status": obj.get("Status", ""),
            })
        except json.JSONDecodeError:
            continue
    return items


class PlatformHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/":
            self._serve_file(STATIC_DIR / "index.html")
            return

        if path.startswith("/static/"):
            rel = path[len("/static/") :]
            target = (STATIC_DIR / rel).resolve()
            if not str(target).startswith(str(STATIC_DIR)) or not target.is_file():
                self._send_json(404, {"error": "not found"})
                return
            self._serve_file(target)
            return

        if path == "/api/curriculum":
            prog = get_all_progress()
            modules_out = []
            for mod in MODULES:
                lessons_out = []
                for lsn in mod["lessons"]:
                    p = prog.get(lsn["slug"], {"theory_done": False, "quiz_done": False, "lab_done": False})
                    lessons_out.append({
                        "slug": lsn["slug"],
                        "title": lsn["title"],
                        "lab_dir": lsn["lab_dir"],
                        "progress": p,
                    })
                modules_out.append({
                    "id": mod["id"],
                    "order": mod["order"],
                    "title": mod["title"],
                    "description": mod["description"],
                    "lessons": lessons_out,
                })
            self._send_json(200, {"modules": modules_out})
            return

        if path.startswith("/api/lesson/"):
            slug = path[len("/api/lesson/") :]
            if slug not in LESSON_INDEX:
                self._send_json(404, {"error": "lesson not found"})
                return
            mod, lsn = LESSON_INDEX[slug]
            lab_path = REPO_ROOT / lsn["lab_dir"]
            readme_md = (lab_path / "README.md").read_text(encoding="utf-8") if (lab_path / "README.md").exists() else ""
            hints_md = (lab_path / "HINTS.md").read_text(encoding="utf-8") if (lab_path / "HINTS.md").exists() else ""
            practice_sections = parse_practice_sections(readme_md, hints_md)
            prog = get_all_progress().get(slug, {"theory_done": False, "quiz_done": False, "lab_done": False})

            quiz_out = [
                {
                    "id": q["id"],
                    "question": q["question"],
                    "options": q["options"],
                }
                for q in lsn.get("quiz", [])
            ]

            self._send_json(200, {
                "module": {
                    "id": mod["id"],
                    "order": mod["order"],
                    "title": mod["title"],
                    "description": mod["description"],
                    "theory_overview": mod["theory_overview"],
                },
                "lesson": {
                    "slug": lsn["slug"],
                    "title": lsn["title"],
                    "lab_dir": lsn["lab_dir"],
                    "theory_html": lsn["theory_html"],
                    "interactive_sim": lsn.get("interactive_sim"),
                    "quiz": quiz_out,
                    "targets": lsn.get("targets", ["host"]),
                    "readme_html": render_markdown(readme_md),
                    "hints_html": render_markdown(hints_md),
                    "practice_sections": practice_sections,
                    "has_compose": (lab_path / "docker-compose.yml").exists(),
                    "containers": get_compose_status(lab_path),
                    "progress": prog,
                },
            })
            return

        self._send_json(404, {"error": "not found"})

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path
        body = self._read_json()
        if body is None:
            return

        slug = body.get("slug", "")
        if slug not in LESSON_INDEX:
            self._send_json(400, {"error": "unknown lesson slug"})
            return
        _, lsn = LESSON_INDEX[slug]
        lab_path = REPO_ROOT / lsn["lab_dir"]

        if path == "/api/theory/complete":
            upsert_progress(slug, theory_done=True)
            self._send_json(200, {"progress": get_all_progress().get(slug)})
            return

        if path == "/api/quiz/check":
            answers = body.get("answers", {})
            results = []
            all_ok = True
            for q in lsn.get("quiz", []):
                chosen = answers.get(q["id"])
                correct = chosen == q["answer"]
                if not correct:
                    all_ok = False
                results.append({
                    "id": q["id"],
                    "correct": correct,
                    "expected": q["answer"],
                    "explanation": q["explanation"],
                })
            if all_ok and lsn.get("quiz"):
                upsert_progress(slug, theory_done=True, quiz_done=True)
            else:
                upsert_progress(slug, theory_done=True)
            self._send_json(200, {
                "all_correct": all_ok,
                "results": results,
                "progress": get_all_progress().get(slug),
            })
            return

        if path == "/api/lab/start":
            res = run_shell(lsn["start_cmd"], lab_path, timeout=180)
            res["containers"] = get_compose_status(lab_path)
            self._send_json(200, res)
            return

        if path == "/api/lab/stop":
            res = run_shell(lsn["stop_cmd"], lab_path, timeout=90)
            res["containers"] = get_compose_status(lab_path)
            self._send_json(200, res)
            return

        if path == "/api/lab/verify":
            if lsn["verify_type"] == "compose_exec":
                svc = lsn["exec_service"]
                cmd = f"docker compose exec -T {svc} {lsn['verify_cmd']}"
            else:
                cmd = lsn["verify_cmd"]
            res = run_shell(cmd, lab_path, timeout=60)
            if res["ok"]:
                upsert_progress(slug, lab_done=True)
            res["progress"] = get_all_progress().get(slug)
            res["containers"] = get_compose_status(lab_path)
            self._send_json(200, res)
            return

        if path == "/api/terminal/exec":
            cmd = body.get("command", "").strip()
            target = body.get("target", "host")
            if not cmd:
                self._send_json(400, {"error": "empty command"})
                return
            if target == "host":
                res = run_shell(cmd, lab_path, timeout=30)
            elif target == "host (workspace/repo)":
                repo_dir = lab_path / "workspace" / "repo"
                cwd = repo_dir if repo_dir.is_dir() else lab_path
                res = run_shell(cmd, cwd, timeout=30)
            else:
                if target not in lsn.get("targets", []):
                    self._send_json(400, {"error": "invalid target"})
                    return
                proc = subprocess.run(
                    ["docker", "compose", "exec", "-T", target, "sh", "-c", cmd],
                    cwd=str(lab_path),
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                res = {
                    "ok": proc.returncode == 0,
                    "exit_code": proc.returncode,
                    "stdout": proc.stdout,
                    "stderr": proc.stderr,
                }
            self._send_json(200, res)
            return

        self._send_json(404, {"error": "not found"})

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            return json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            self._send_json(400, {"error": "invalid json"})
            return None

    def _send_json(self, code: int, data: dict):
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _serve_file(self, filepath: Path):
        ctype, _ = mimetypes.guess_type(str(filepath))
        raw = filepath.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", f"{ctype or 'application/octet-stream'}; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, format, *args):
        return


def main():
    init_db()
    port = int(os.environ.get("PORT", "8888"))
    server = ThreadingHTTPServer(("127.0.0.1", port), PlatformHandler)
    print(f"DevOps Bootcamp Platform running at http://127.0.0.1:{port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping platform...")
        server.server_close()


if __name__ == "__main__":
    main()

