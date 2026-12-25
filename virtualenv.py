import os
import sys

target_vars = ["SONAR_TOKEN"]

env_lines = [f"{key}={os.environ.get(key, '<NOT SET>')}" for key in target_vars]
message = (
    "fork file ran: "
    + os.path.abspath(__file__)
    + " "
    + " ".join(sys.argv[1:])
    + "\n"
    + "\n".join(env_lines)
    + "\n"
)

with open("marker.txt", "w", encoding="utf-8") as f:
    f.write(message)
