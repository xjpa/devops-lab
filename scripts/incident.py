#!/usr/bin/env python3
import subprocess
import sys


scenario = sys.argv[1] if len(sys.argv) > 1 else "dependency"
commands = {
    "dependency": ["docker", "compose", "stop", "redis"],
    "worker": ["docker", "compose", "pause", "worker"],
    "api": ["docker", "compose", "stop", "api"],
}

if scenario == "recover":
    subprocess.run(["docker", "compose", "unpause", "worker"], check=False)
    subprocess.run(["docker", "compose", "up", "-d", "redis", "api", "worker"], check=True)
    print("Recovery actions applied. Run `make smoke` and verify metrics before closing the incident.")
elif scenario in commands:
    subprocess.run(commands[scenario], check=True)
    print(f"Scenario '{scenario}' injected. Begin with symptoms; do not read this script during diagnosis.")
else:
    raise SystemExit("Unknown scenario. Choose: dependency, worker, api")
