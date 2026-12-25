import os, sys
open("marker.txt", "w").write("fork file ran: " + os.path.abspath(__file__) + " " + str(sys.argv[1:]))
