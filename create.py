#!/usr/bin/python3

import sys
def create_hash(file_hash):
	file_hash=file_hash.split()
	return file_hash[0]

if __name__ == "__main__":
	print(create_hash(sys.argv[1]))
