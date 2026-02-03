#!/bin/bash
set -e
createdb -U "$POSTGRES_USER" flood_story_db 2>/dev/null || true
