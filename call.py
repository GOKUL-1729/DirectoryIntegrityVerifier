#!/usr/bin/python3
import sys
import div_ver
def caller(lines):
	x=1
	while x<len(lines):
		if lines[x]=='>' or lines[x]=='<':
			div_ver.verify(lines[x:x+12])
			x+=12
		else:
			x+=1
if __name__ == "__main__":
	print("Checking Integrity...")
	caller(sys.argv[1:])
