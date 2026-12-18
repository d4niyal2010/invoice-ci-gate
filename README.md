# invoice-ci-gate
CI gate that blocks incorrect invoice calculations from reaching main

##How it works
- Test run on Python 3.12, 3.13, and 3.14 on Ubuntu and Windows
- All 6 jobs must pass before code can merge into main
- PR#1 shows a wrong discount being blocked, then fixed
