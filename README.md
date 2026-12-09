# Law Firm AI Infrastructure: a 14-lesson course and 5-session build sprint

A self-study course for designing and building a law firm's internal AI environment on Claude: context layers, skills, agents, connectors to Microsoft 365 and iManage, governance and testing. Every lab uses Harrow & Pike LLP, a fictional 650-lawyer firm.

**Start here:** open `index.html` (or the GitHub Pages site) and begin with Lesson 1.

## What's in the repo
- `index.html`: course home and progress map
- `lessons/`: one page per session, each with a podcast script, study guide, quiz and lab
- `assets/`: shared styles and scripts
- `lab-files/harrow-pike/`: synthetic documents for the labs (playbooks, a deal data room, an employee handbook, firm policies, test sets, answer keys and reference solutions)
- `lessons-src/`: lesson source files; `build.py` turns them into pages
- `tools/`: scripts that generate the synthetic lab files

## Rebuilding after edits
```
pip install markdown
python3 build.py
```

## Publishing on GitHub Pages
Settings > Pages > Deploy from a branch > `main` / root.

## Important
All lab documents are fictional. Never put real client or firm information into a personal AI account. Product and market facts were checked in December 2026; each lesson lists its sources.
