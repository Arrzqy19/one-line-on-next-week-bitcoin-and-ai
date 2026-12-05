#!/usr/bin/env python3
"""Entry for make.fun bounty "One Line on Next Week: Bitcoin and AI Agents".

Prints the one-line entry exactly as submitted.
Deterministic, no network access, no file reads.
"""

LINE = "Next week an AI agent will make its first million trading Bitcoin \u2014 and lose it the same afternoon to another AI agent that read the same tweet half a second faster."

if __name__ == "__main__":
    print(LINE)
