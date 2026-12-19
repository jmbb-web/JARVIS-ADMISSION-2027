import json,pathlib
p=pathlib.Path("status.json")
data=json.loads(p.read_text())
lines=["# Public admissions monitoring report","","Automated page-change signals only; not verified admission results.","","| Source | Status | Link |","|---|---|---|"]
for name,v in data.items():
    lines.append(f"| {name} | {v['status']} | [Source]({v['url']}) |")
lines+=["","## Manual verification queue","- Official final intake and rollover","- Three-year admission results and waitlist","- Official conversion rules and eligibility","- Fees, tuition, employment and licensing","- Duplicate application rules","- Personal results must be checked privately"]
pathlib.Path("REPORT.md").write_text("\n".join(lines)+"\n")
