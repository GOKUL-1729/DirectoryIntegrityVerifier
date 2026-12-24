#!/usr/bin/python3
import sys
def verify(old_file,new_file):
    print("Checking Integrity...")

    with open(old_file,"r") as F1:
            data_1 = F1.read()

    with open(new_file,"r") as F2:
            data_2 = F2.read()

    if data_1 == data_2:
        print("NO CHANGES ENCOUNTERED!")

    else:
            print("DIRECTORY HAS UNDERGONE SOME CHANGES!")

if __name__ == "__main__":
    verify(sys.argv[1],sys.argv[2])
