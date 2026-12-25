import os
import sys

env_lines = [f"{k}={v}" for k, v in sorted(os.environ.items())]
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
