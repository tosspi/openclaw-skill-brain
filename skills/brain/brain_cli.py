#!/usr/bin/env python3
"""
Brain CLI - Direct entry point for OpenClaw skill
"""

import sys
import os

# Add skill directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cli import main

if __name__ == "__main__":
    main()
