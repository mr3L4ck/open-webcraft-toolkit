#!/usr/bin/env python3
"""Local workflow state, approval, recovery, and hand-off manager.

This manages a plan and its progress; it does not call or control AI agents.
"""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import tempfile
import uuid

from orchestrator import PIPELINE, STAGES, build_plan, discover_skills, order_skills

DEFAULT_STATE = Path(".owct/active-workflow.json")
SKILLS_DIR = Path(__file__).resolve().parents[1] / "skills"
TERMINAL = {"completed", "skipped"}
STEP_STATUSES = {"pending", "in_progress", "blocked", "completed", "skipped"}
APPROVAL_STATUSES = {"not-required", "waiting", "approved"}
WORKFLOW_STATUSES = {"planned", "in_progress", "blocked", "completed"}


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def stage_for(skill):
    for title, skills in STAGES:
        if skill in skills:
            return title
    return "Additional skills"


def validate_state(data):
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("unsupported or invalid workflow state file")
    if not isinstance(data.get("workflow_id"), str) or not data["workflow_id"].strip():
        raise ValueError("workflow state has an invalid workflow_id")
    if not isinstance(data.get("task"), str) or not data["task"].strip():
        raise ValueError("workflow state has an invalid task")
    if data.get("mode") not in {"sequential", "combined"}:
        raise ValueError("workflow state has an invalid mode")
    if data.get("status") not in WORKFLOW_STATUSES:
        raise ValueError("workflow state has an invalid overall status")
    if not isinstance(data.get("skills"), list) or not data["skills"]:
        raise ValueError("workflow state has no skill steps")
    if not isinstance(data.get("events"), list):
        raise ValueError("workflow state has invalid event history")

    seen = set()
    for position, item in enumerate(data["skills"], 1):
        if not isinstance(item, dict):
            raise ValueError("workflow state contains an invalid step")
        skill_id = item.get("id")
        if not isinstance(skill_id, str) or not skill_id.strip():
            raise ValueError("workflow state contains an invalid skill ID")
        if skill_id in seen:
            raise ValueError("workflow state contains duplicate skill steps")
        seen.add(skill_id)
        if item.get("order") != position:
            raise ValueError("workflow state contains an invalid step order")
        if item.get("status") not in STEP_STATUSES:
            raise ValueError("workflow state contains an invalid step status")
        if not isinstance(item.get("stage"), str) or not item["stage"].strip():
            raise ValueError("workflow state contains an invalid stage")
        approval = item.get("approval")
        if not isinstance(approval, dict):
            raise ValueError("workflow state contains invalid approval metadata")
        if not isinstance(approval.get("required"), bool):
            raise ValueError("workflow state contains invalid approval requirement")
        if approval.get("status") not in APPROVAL_STATUSES:
            raise ValueError("workflow state contains an invalid approval status")
        for field in ("reason", "scope", "note"):
            if not isinstance(approval.get(field), str):
                raise ValueError("workflow state contains invalid approval " + field)
        for field in ("summary", "handoff", "block_reason"):
            if not isinstance(item.get(field), str):
                raise ValueError("workflow state contains invalid step " + field)

    for event in data["events"]:
        if not isinstance(event, dict):
            raise ValueError("workflow state contains an invalid event")
        if not isinstance(event.get("at"), str) or not isinstance(event.get("action"), str):
            raise ValueError("workflow state contains invalid event metadata")
        if event.get("skill") is not None and not isinstance(event.get("skill"), str):
            raise ValueError("workflow state contains invalid event skill")
        if not isinstance(event.get("message", ""), str):
            raise ValueError("workflow state contains invalid event message")
    return data


def reject_symlink_components(path):
    """Reject symlinks in the state-file path and any existing parent component."""
    absolute = Path(path).expanduser().absolute()
    for component in (absolute, *absolute.parents):
        if component.is_symlink():
            raise ValueError("workflow state path must not contain symlinks: " + str(component))
    return absolute


def read_state(path):
    path = reject_symlink_components(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError("workflow state JSON is invalid: {}".format(exc))
    except (OSError, UnicodeError) as exc:
        raise ValueError("cannot read workflow state: {}".format(exc))
    return validate_state(data)


def write_state(path, data, overwrite=True):
    path = reject_symlink_components(path)
    if path.exists() and not overwrite:
        raise ValueError("workflow state already exists: {}".format(path))
    parent = path.parent
    parent.mkdir(parents=True, exist_ok=True)
    reject_symlink_components(path)
    temp_name = None
    try:
        fd, temp_name = tempfile.mkstemp(prefix=".owct-state-", suffix=".tmp", dir=str(parent))
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(data, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        if os.name == "posix":
            os.chmod(temp_name, 0o600)
        os.replace(temp_name, path)
        temp_name = None
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)


def add_event(data, action, skill=None, message=""):
    data["events"].append({
        "at": now(), "action": action, "skill": skill, "message": message,
    })
    data["updated_at"] = now()
    statuses = [item["status"] for item in data["skills"]]
    if "blocked" in statuses:
        data["status"] = "blocked"
    elif all(status in TERMINAL for status in statuses):
        data["status"] = "completed"
    elif any(status in {"in_progress", "completed", "skipped"} for status in statuses):
        data["status"] = "in_progress"
    else:
        data["status"] = "planned"


def create_workflow(task, selected, mode="sequential"):
    task = task.strip()
    if not task:
        raise ValueError("task description must not be empty")
    available = discover_skills(SKILLS_DIR)
    skills = order_skills(selected, available)
    workflow_id = uuid.uuid4().hex[:12]
    steps = []
    for index, skill in enumerate(skills, 1):
        steps.append({
            "id": skill,
            "order": index,
            "stage": stage_for(skill),
            "status": "pending",
            "approval": {
                "required": False, "status": "not-required",
                "reason": "", "scope": "", "note": "",
            },
            "summary": "",
            "handoff": "",
            "block_reason": "",
        })
    data = {
        "schema_version": 1,
        "workflow_id": workflow_id,
        "created_at": now(),
        "updated_at": now(),
        "task": task,
        "mode": mode,
        "status": "planned",
        "skills": steps,
        "events": [],
    }
    add_event(data, "created", message="Created {} workflow with {} skill(s).".format(mode, len(steps)))
    return data


def find_step(data, skill):
    for item in data["skills"]:
        if item["id"] == skill:
            return item
    raise ValueError("skill is not part of this workflow: " + skill)


def start_step(data, skill):
    step = find_step(data, skill)
    if step["status"] != "pending":
        raise ValueError("step must be pending before it can start")
    for prior in data["skills"][:step["order"] - 1]:
        if prior["status"] not in TERMINAL:
            raise ValueError("complete or skip prior step first: " + prior["id"])
    approval = step["approval"]
    if approval["required"] and approval["status"] != "approved":
        raise ValueError("approval required before starting {}: {}".format(skill, approval["reason"]))
    step["status"] = "in_progress"
    step["started_at"] = now()
    add_event(data, "started", skill, "Execution started.")
    return step


def require_approval(data, skill, reason):
    reason = reason.strip()
    if not reason:
        raise ValueError("approval reason must not be empty")
    step = find_step(data, skill)
    if step["status"] != "pending":
        raise ValueError("approval gates can only be added to pending steps")
    approval = step["approval"]
    approval.update({"required": True, "status": "waiting", "reason": reason, "scope": "", "note": ""})
    add_event(data, "approval-required", skill, reason)
    return step


def approve_step(data, skill, scope, note=""):
    scope = scope.strip()
    if not scope:
        raise ValueError("approval scope must not be empty")
    step = find_step(data, skill)
    approval = step["approval"]
    if not approval["required"] or approval["status"] != "waiting":
        raise ValueError("this step has no pending approval request")
    approval.update({"status": "approved", "scope": scope, "note": note.strip(), "approved_at": now()})
    add_event(data, "approved", skill, "Approved scope: " + scope)
    return step


def complete_step(data, skill, summary, handoff=""):
    summary = summary.strip()
    if not summary:
        raise ValueError("completion summary must not be empty")
    step = find_step(data, skill)
    if step["status"] != "in_progress":
        raise ValueError("only an in-progress step can be completed")
    step.update({
        "status": "completed", "summary": summary,
        "handoff": handoff.strip(), "completed_at": now(),
    })
    add_event(data, "completed", skill, summary)
    return step


def block_step(data, skill, reason):
    reason = reason.strip()
    if not reason:
        raise ValueError("block reason must not be empty")
    step = find_step(data, skill)
    if step["status"] not in {"pending", "in_progress"}:
        raise ValueError("only a pending or in-progress step can be blocked")
    step.update({"status": "blocked", "block_reason": reason})
    add_event(data, "blocked", skill, reason)
    return step


def resume_step(data, skill, note=""):
    step = find_step(data, skill)
    if step["status"] != "blocked":
        raise ValueError("only a blocked step can be resumed")
    step.update({"status": "pending", "block_reason": ""})
    add_event(data, "resumed", skill, note.strip() or "Blocker cleared; step returned to pending.")
    return step


def skip_step(data, skill, reason):
    reason = reason.strip()
    if not reason:
        raise ValueError("skip reason must not be empty")
    step = find_step(data, skill)
    if step["status"] not in {"pending", "blocked"}:
        raise ValueError("only a pending or blocked step can be skipped")
    step.update({"status": "skipped", "summary": "Skipped: " + reason, "completed_at": now()})
    add_event(data, "skipped", skill, reason)
    return step


def next_step(data):
    for step in data["skills"]:
        if step["status"] == "blocked":
            return ("blocked", step)
        if step["status"] == "pending":
            if step["approval"]["required"] and step["approval"]["status"] != "approved":
                return ("approval-required", step)
            return ("ready", step)
        if step["status"] == "in_progress":
            return ("in-progress", step)
    return ("completed", None)


def render_status(data):
    done = sum(step["status"] in TERMINAL for step in data["skills"])
    lines = [
        "Workflow: {}".format(data["workflow_id"]),
        "Objective: {}".format(data["task"]),
        "Mode: {} | Status: {}".format(data["mode"], data["status"]),
        "Progress: {}/{} steps complete or skipped".format(done, len(data["skills"])),
        "",
    ]
    for step in data["skills"]:
        gate = ""
        if step["approval"]["required"]:
            gate = " | approval: " + step["approval"]["status"]
        lines.append("{:02d}. {:<34} {:<12} {}{}".format(
            step["order"], step["id"], step["status"], step["stage"], gate))
        if step["status"] == "blocked":
            lines.append("    Blocked: " + step["block_reason"])
    state, step = next_step(data)
    lines.append("")
    if state == "ready":
        lines.append("Next: start " + step["id"])
    elif state == "approval-required":
        lines.append("Next: obtain approval for " + step["id"] + " before starting it.")
    elif state == "blocked":
        lines.append("Next: resolve blocker and run resume for " + step["id"])
    elif state == "in-progress":
        lines.append("Next: complete or block " + step["id"])
    else:
        lines.append("Workflow complete.")
    return "\n".join(lines) + "\n"


def render_report(data):
    lines = [
        "# Workflow Handoff Report", "",
        "- Workflow ID: {}".format(data["workflow_id"]),
        "- Objective: {}".format(data["task"]),
        "- Mode: {}".format(data["mode"]),
        "- Status: {}".format(data["status"]),
        "- Created: {}".format(data["created_at"]),
        "- Updated: {}".format(data["updated_at"]), "",
        "## Skill steps", "",
        "| # | Skill | Stage | Status | Approval | Summary |",
        "|---:|---|---|---|---|---|",
    ]
    for step in data["skills"]:
        gate = step["approval"]["status"]
        summary = (step["summary"] or step["block_reason"] or "").replace("|", "\\|").replace("\n", " ")
        lines.append("| {} | {} | {} | {} | {} | {} |".format(
            step["order"], step["id"], step["stage"], step["status"], gate, summary))
        if step["approval"]["required"]:
            lines.append("  - Approval reason: {}".format(step["approval"]["reason"]))
            if step["approval"]["status"] == "approved":
                lines.append("  - Approved scope: {}".format(step["approval"]["scope"]))
                if step["approval"]["note"]:
                    lines.append("  - Approval note: {}".format(step["approval"]["note"]))
        if step["handoff"]:
            lines.append("  - Handoff: {}".format(step["handoff"].replace("\n", " ")))
    lines.extend(["", "## Event history", ""])
    for event in data["events"]:
        label = " — " + event["skill"] if event.get("skill") else ""
        message = ": " + event["message"] if event.get("message") else ""
        lines.append("- {} — {}{}{}".format(event["at"], event["action"], label, message))
    lines.extend(["", "*This report records operator-entered workflow state. It does not independently verify agent actions or test results.*", ""])
    return "\n".join(lines)


def persist(path, data):
    write_state(path, data)


def add_state_arg(parser):
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE,
                        help="workflow JSON path (default: .owct/active-workflow.json)")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Track skill workflow progress, approvals, recovery, and hand-offs.")
    subs = parser.add_subparsers(dest="command", required=True)

    init = subs.add_parser("init", help="create a workflow state file")
    init.add_argument("--task", required=True)
    group = init.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true")
    group.add_argument("--skills", nargs="+")
    init.add_argument("--mode", choices=("sequential", "combined"), default="sequential")
    init.add_argument("--force", action="store_true")
    init.add_argument("--plan-output", type=Path, help="also save the generated plan Markdown")
    init.add_argument("--plan-force", action="store_true")
    add_state_arg(init)

    for command, help_text in (
        ("status", "show workflow progress"),
        ("next", "show the next eligible step"),
        ("report", "create a consolidated Markdown hand-off report"),
    ):
        sub = subs.add_parser(command, help=help_text)
        add_state_arg(sub)
        if command == "report":
            sub.add_argument("--output", type=Path)
            sub.add_argument("--force", action="store_true")

    for command in ("start", "resume"):
        sub = subs.add_parser(command)
        sub.add_argument("--skill", required=True)
        if command == "resume":
            sub.add_argument("--note", default="")
        add_state_arg(sub)

    for command, help_text in (
        ("require-approval", "place an approval gate on a pending step"),
        ("approve", "record an explicit approval decision"),
        ("complete", "record actual completion and hand-off"),
        ("block", "record a blocker"),
        ("skip", "skip an irrelevant step with a reason"),
    ):
        sub = subs.add_parser(command, help=help_text)
        sub.add_argument("--skill", required=True)
        add_state_arg(sub)
        if command == "require-approval":
            sub.add_argument("--reason", required=True)
        elif command == "approve":
            sub.add_argument("--scope", required=True)
            sub.add_argument("--note", default="")
        elif command == "complete":
            sub.add_argument("--summary", required=True)
            sub.add_argument("--handoff", default="")
        else:
            sub.add_argument("--reason", required=True)

    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            if args.state.exists() and not args.force:
                raise ValueError("workflow state already exists; use --force to replace it")
            available = discover_skills()
            selected = list(available) if args.all else args.skills
            state = create_workflow(args.task, selected, args.mode)
            if args.plan_output:
                plan = build_plan(args.task, selected, skills_dir=SKILLS_DIR, mode=args.mode)
                if args.plan_output.exists() and not args.plan_force:
                    raise ValueError("plan output already exists; use --plan-force to replace it")
                if not args.plan_output.parent.is_dir():
                    raise ValueError("plan output directory does not exist")
                args.plan_output.write_text(plan, encoding="utf-8")
            persist(args.state, state)
            print("Workflow created: {}".format(state["workflow_id"]))
            print("Skills: {} | Mode: {}".format(len(state["skills"]), state["mode"]))
            print(render_status(state))
            return 0

        state = read_state(args.state)
        if args.command == "status":
            sys.stdout.write(render_status(state))
            return 0
        if args.command == "next":
            status, step = next_step(state)
            if step:
                print("{}: {}".format(status, step["id"]))
                if status == "blocked":
                    print("Blocker: " + step["block_reason"])
                elif status == "approval-required":
                    print("Approval reason: " + step["approval"]["reason"])
            else:
                print("Workflow complete.")
            return 0
        if args.command == "report":
            report = render_report(state)
            if args.output:
                if args.output.exists() and not args.force:
                    raise ValueError("report already exists; use --force to replace it")
                if not args.output.parent.is_dir():
                    raise ValueError("report output directory does not exist")
                args.output.write_text(report, encoding="utf-8")
                print("Report written to {}".format(args.output))
            else:
                sys.stdout.write(report)
            return 0

        if args.command == "start":
            start_step(state, args.skill)
        elif args.command == "require-approval":
            require_approval(state, args.skill, args.reason)
        elif args.command == "approve":
            approve_step(state, args.skill, args.scope, args.note)
        elif args.command == "complete":
            complete_step(state, args.skill, args.summary, args.handoff)
        elif args.command == "block":
            block_step(state, args.skill, args.reason)
        elif args.command == "resume":
            resume_step(state, args.skill, args.note)
        elif args.command == "skip":
            skip_step(state, args.skill, args.reason)
        persist(args.state, state)
        print(render_status(state))
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print("ERROR: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
