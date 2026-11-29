# -*- coding: utf-8 -*-
"""IDM Session Manager (v1.0.1) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "IDM Session Manager"
    version: str = "v1.0.1"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
