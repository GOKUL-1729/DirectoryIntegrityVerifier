#!/usr/bin/python3
def verify(data):
    if data[0] == '<':
        print("THE FILE IS DELETED")
    elif data[0] == '>':
        print("THE FILE IS CREATED")