#!/usr/bin/python3
def verify(line):
	if line[0] == '<':
		print("This file was removed: ",line[10])
	elif line[0] == '>':
		print("This file was added: ",line[10])
	else:
		print("Error string: ",line))
