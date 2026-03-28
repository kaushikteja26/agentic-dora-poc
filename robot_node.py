#!/usr/bin/env python3
from dora import Node

def main():
    node = Node()
    print("[Robot] Node started. Waiting for instructions...")

    for event in node:
        if event["type"] == "INPUT" and event["id"] == "agent_command":
            command_str = event["value"][0].as_py()
            print(f"[Robot] SUCCESS! Received executable command: {command_str}")

if __name__ == '__main__':
    main()
