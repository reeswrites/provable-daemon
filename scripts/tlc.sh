#!/bin/sh
# Run TLC on the consent protocol. Usage: scripts/tlc.sh [MC|RedTeam|RedTeamReadOnly]
# 🤖 Claude draft (not Rees's words).
set -e
CFG="${1:-MC}"
JAVA="${JAVA:-/opt/homebrew/opt/openjdk/bin/java}"
JAR="${TLA2TOOLS:-$HOME/.local/share/tlaplus/tla2tools.jar}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
META="${TMPDIR:-/tmp}/provable-daemon-tlc"
cd "$ROOT/spec/formal"
exec "$JAVA" -XX:+UseParallelGC -cp "$JAR" tlc2.TLC -config "$CFG.cfg" -workers auto -deadlock -metadir "$META" ConsentProtocol.tla
