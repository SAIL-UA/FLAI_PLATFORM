#!/usr/bin/env bash
set -euo pipefail

# ---------- helpers ----------
check_docker() { docker info >/dev/null 2>&1; }

compose() {
  if docker compose version >/dev/null 2>&1; then
    docker compose "$@"
  else
    docker-compose "$@"
  fi
}

start_docker_desktop() {
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*)
      echo "🐳 Docker is not running. Attempting to start Docker Desktop (Windows)..."
      powershell.exe -NoProfile -Command '
        $p1 = Join-Path $env:ProgramFiles "Docker\Docker\Docker Desktop.exe"
        $p2 = Join-Path ${env:ProgramFiles(x86)} "Docker\Docker\Docker Desktop.exe"
        if (Test-Path $p1) { Start-Process $p1; exit 0 }
        if (Test-Path $p2) { Start-Process $p2; exit 0 }
        Write-Host "Docker Desktop not found in Program Files."
        exit 1
      '
      ;;
    Darwin)
      echo "🐳 Docker is not running. Attempting to start Docker Desktop (macOS)..."
      open -a Docker
      ;;
    *)
      echo "🐳 Docker is not running. Start Docker and re-run." >&2
      return 1
      ;;
  esac
}

MAP_PID=""
INFO_PID=""

cleanup() {
  # stop background node services
  if [[ -n "${MAP_PID}" ]]; then kill "${MAP_PID}" 2>/dev/null || true; fi
  if [[ -n "${INFO_PID}" ]]; then kill "${INFO_PID}" 2>/dev/null || true; fi

  # ensure they actually exit (avoid lingering processes)
  if [[ -n "${MAP_PID}" ]]; then wait "${MAP_PID}" 2>/dev/null || true; fi
  if [[ -n "${INFO_PID}" ]]; then wait "${INFO_PID}" 2>/dev/null || true; fi

  # Optional: stop Neo4j on exit (uncomment if you want)
  # pushd "FLAI-ontology_construction-" >/dev/null
  # compose stop neo4j
  # popd >/dev/null
}
trap cleanup EXIT INT TERM

# ---------- Docker ----------
if ! check_docker; then
  start_docker_desktop

  echo "⏳ Waiting for Docker to start..."
  timeout_s=180
  start_ts=$SECONDS
  until check_docker; do
    sleep 2
    printf "."
    if (( SECONDS - start_ts > timeout_s )); then
      echo ""
      echo "❌ Timed out waiting for Docker (${timeout_s}s). Start Docker Desktop manually and retry." >&2
      exit 1
    fi
  done
  echo ""
  echo "✅ Docker is ready!"
else
  echo "✅ Docker is already running."
fi

# ---------- Map Service (3001) ----------
echo "Starting Map Service..."
pushd "AI-ASSIST-MAP" >/dev/null
npm install --silent
npm start &
MAP_PID=$!
popd >/dev/null

# ---------- Infographics Service (5173) ----------
echo "Starting Infographics Service..."
pushd "AI_powered_infographic_generator/Frontend" >/dev/null
npm install --silent
npm run dev -- --port 5173 &
INFO_PID=$!
popd >/dev/null

# ---------- Neo4j (7474/7687) ----------
echo "Starting Neo4j Knowledge Graph..."
pushd "FLAI-ontology_construction-" >/dev/null
compose up -d neo4j
popd >/dev/null

# ---------- Gateway (3000) ----------
echo "Starting FLAI Gateway..."
pushd "flai-platform" >/dev/null
npm install --silent   # <-- this fixes: 'next' is not recognized
npm run dev            # foreground; Ctrl+C triggers cleanup trap
popd >/dev/null