# TCP & UDP Client-Server in Python

This repository contains Python examples of **TCP** and **UDP** client-server applications.  
It demonstrates how to create networked programs, handle client messages, and send responses based on simple commands.

## Features

- **TCP Server & Client**
  - Handles multiple clients using threading
  - Supports command-based responses:
    - `A`: Sorts text in descending order
    - `C`: Sorts text in ascending order
    - `D`: Converts text to uppercase
    - Others: Returns message as-is
  - Reliable, connection-based communication

- **UDP Server & Client**
  - Connectionless communication
  - Sends and receives messages using `sendto` / `recvfrom`
  - Same command-based response logic as TCP

- **Learning Goals**
  - Understand the difference between TCP and UDP protocols
  - Learn basic socket programming in Python
  - Explore networking concepts like ports, IP addresses, and message encoding/decoding
  - Visualize packet transmission using Wireshark

## How to Run

1. Start the server:
   ```bash
   python tcp_server.py   # or udp_server.py
