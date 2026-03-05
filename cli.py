import argparse
from pathlib import Path
from diff_parser import parse_diff
from summarizer import summarize
from checklist import build_checklist
from risk_rules import detect_risks

def run(argv=None):
    p=argparse.ArgumentParser(prog='pr-context-summarizer', description='Summarize PR diffs for faster code review.')
    sub=p.add_subparsers(dest='cmd', required=True)

    s=sub.add_parser('summarize')
    s.add_argument('--diff', required=True)

    c=sub.add_parser('checklist')
    c.add_argument('--diff', required=True)

    r=sub.add_parser('risks')
    r.add_argument('--diff', required=True)

    args=p.parse_args(argv)
    files=parse_diff(Path(args.diff))

    if args.cmd=='summarize':
        print(summarize(files))
    elif args.cmd=='checklist':
        for i, item in enumerate(build_checklist(files), start=1):
            print(f"{i}. {item}")
    elif args.cmd=='risks':
        for risk in detect_risks(files):
            print(f"[{risk['severity']}] {risk['message']}")
    return 0
