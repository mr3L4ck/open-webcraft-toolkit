#!/usr/bin/env python3
"""Generate provider-neutral plans for one, selected, or all toolkit skills."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
STAGES = (
    ("Discovery and product direction", ("project-memory", "competitor-intelligence", "product-naming", "brand-identity")),
    ("Architecture and user experience", ("architecture-diagrams", "database-backend-architect", "ai-humanizer", "ux-accessibility-auditor")),
    ("Trust and quality", ("security-auditor", "ip-protection", "automated-qa-testing")),
    ("Performance, launch, and operations", ("performance-optimizer", "seo-geo-optimizer", "devops-deployment-engineer", "api-documentation-engineer", "maintenance-monitoring-engineer")),
    ("Business optimization", ("analytics-conversion-optimizer", "saas-monetization-architect")),
)
PIPELINE = tuple(skill for _, skills in STAGES for skill in skills)


def discover_skills(skills_dir=SKILLS_DIR):
    if skills_dir.is_symlink() or not skills_dir.is_dir():
        raise ValueError("skills directory is missing or must not be a symlink")
    found = {}
    for entry in skills_dir.iterdir():
        if entry.name == "README.md":
            continue
        if entry.is_symlink():
            raise ValueError("skill directory must not be a symlink: " + entry.name)
        if not entry.is_dir():
            raise ValueError("unexpected file in skills directory: " + entry.name)
        skill_file = entry / "SKILL.md"
        if skill_file.is_symlink() or not skill_file.is_file():
            raise ValueError("skill package is missing a regular SKILL.md: " + entry.name)
        found[entry.name] = skill_file
    return found


def order_skills(selected, available):
    selected = set(selected)
    unknown = sorted(selected - set(available))
    if unknown:
        raise ValueError("unknown skill ID(s): " + ", ".join(unknown))
    if not selected:
        raise ValueError("select at least one skill or use --all")
    ordered = [skill for skill in PIPELINE if skill in selected]
    ordered.extend(sorted(selected - set(ordered)))
    return ordered


def build_plan(task, selected, skills_dir=SKILLS_DIR, mode="sequential"):
    task = task.strip()
    if not task:
        raise ValueError("task description must not be empty")
    if mode not in {"sequential", "combined"}:
        raise ValueError("mode must be sequential or combined")
    available = discover_skills(skills_dir)
    ordered = order_skills(selected, available)
    groups = []
    for title, members in STAGES:
        group = [skill for skill in ordered if skill in members]
        if group:
            groups.append((title, group))
    extras = [skill for skill in ordered if all(skill not in members for _, members in STAGES)]
    if extras:
        groups.append(("Additional skills", extras))

    lines = [
        "# Open WebCraft Toolkit — Execution Plan", "",
        "**Objective:** " + task,
        "**Mode:** " + ("Sequential hand-offs" if mode == "sequential" else "One coordinated workflow"),
        "**Skills selected:** {} of {}".format(len(ordered), len(available)), "",
        "## Operating instructions", "",
        "1. Inspect the existing project and current Git status before editing.",
        "2. Read every selected canonical skill and follow its complete workflow and output contract.",
        "3. Separate verified findings, assumptions, recommendations, and unknowns.",
        "4. Use small, reversible changes; preserve working behavior and inspect the final diff.",
        "5. Ask before destructive, production, paid, externally visible, or privacy-sensitive actions.",
        "6. Run relevant checks and report exact commands and actual results; never invent a pass.",
        "7. Keep secrets and real customer data out of prompts, reports, and project memory.", "",
        "## Selected skills", "",
    ]
    for number, skill in enumerate(ordered, 1):
        lines.append("{}. **{}** — skills/{}/SKILL.md".format(number, skill.replace("-", " ").title(), skill))
    lines.extend(["", "## Execution sequence", ""])
    if mode == "combined":
        lines.extend([
            "Coordinate all selected skills in one workflow. Work through the stages in order; do not run dependent or conflicting edits in parallel.",
            "Follow each skill's workflow, safety rules, and output contract. Reconcile conflicting recommendations explicitly.",
            "Some skills may produce analysis or recommendations only; do not force unrelated file changes.", "",
        ])
        for index, (title, skills) in enumerate(groups, 1):
            lines.extend(["### Stage {} — {}".format(index, title), ""])
            for skill in skills:
                lines.append("- **{}**: read skills/{}/SKILL.md; apply it to the objective and hand off verified outputs.".format(skill.replace("-", " ").title(), skill))
            lines.append("")
        lines.extend(["### Final integration", "",
            "Produce one consolidated deliverable: objective and scope; findings by skill; changes; evidence; tests and actual results; approvals; unresolved risks; and next steps. Avoid duplicate findings."])
    else:
        step = 0
        for title, skills in groups:
            lines.extend(["### " + title, ""])
            for skill in skills:
                step += 1
                lines.extend([
                    "#### Step {} — {}".format(step, skill.replace("-", " ").title()), "",
                    "Read skills/{}/SKILL.md and follow its complete workflow, safety rules, and output contract.".format(skill), "",
                    "**Task:** " + task, "",
                    "**Handoff:** Record evidence, decisions, deliverables, tests (or why not run), unresolved risks, and questions for the next step. Do not silently change scope.", "",
                ])
        lines.extend(["## Final integration", "",
            "Consolidate overlapping findings, inspect the full diff, rerun relevant tests, and provide one handoff report. Mark skipped or blocked steps explicitly."])
    lines.extend(["", "---", "*This plan coordinates instructions; the selected AI agent performs the work using its own tools and permissions. It does not make model/API calls or grant capabilities.*", ""])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build an execution plan from one, several, or all toolkit skills.")
    subs = parser.add_subparsers(dest="command", required=True)
    subs.add_parser("list", help="list all canonical skills")
    plan = subs.add_parser("plan", help="generate a Markdown execution plan")
    plan.add_argument("--task", required=True, help="describe the outcome you want")
    choice = plan.add_mutually_exclusive_group(required=True)
    choice.add_argument("--all", action="store_true", help="include every canonical skill")
    choice.add_argument("--skills", nargs="+", help="one or more canonical skill IDs")
    plan.add_argument("--mode", choices=("sequential", "combined"), default="sequential")
    plan.add_argument("--output", type=Path, help="write to a new Markdown file instead of stdout")
    plan.add_argument("--force", action="store_true", help="allow replacing an existing output file")
    args = parser.parse_args(argv)
    try:
        available = discover_skills()
        if args.command == "list":
            for skill in order_skills(available, available):
                print("{}\tskills/{}/SKILL.md".format(skill, skill))
            print("{} skills available.".format(len(available)))
            return 0
        selected = list(available) if args.all else args.skills
        markdown = build_plan(args.task, selected, mode=args.mode)
        if args.output:
            target = args.output.expanduser()
            if target.exists() and not args.force:
                raise ValueError("output already exists; use --force to replace it: {}".format(target))
            if not target.parent.is_dir():
                raise ValueError("output directory does not exist: {}".format(target.parent))
            target.write_text(markdown, encoding="utf-8")
            print("Plan written to {}".format(target))
        else:
            sys.stdout.write(markdown)
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print("ERROR: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
