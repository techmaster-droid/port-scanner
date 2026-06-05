# Port Scanner

## Overview 

A Python-based port scanner that checks which ports are open on a target IP address and identifies common services running on those ports.

## Features
- Scan a range of ports on a target IP address
- Detect open ports
- Identify common services such as:
    -HTTP (80)
    -HTTPS (443)
    -SSH (22)
- Display only open ports
- Notify when no open ports are found

# Technologies
- python
- Socket Programming

## How it works

The scanner attempts to connect to each port in the specified range using Python sockets.

If a connection succeeds, the port is considered open.

If the port is known, the associated service name is displayed.

## How to run

python scanner.py

## Example output

Enter IP: 127.0.0.1
Enter Start Port: 80
Enter End Port: 80
Port 80 is OPEN (HTTP)

Enter IP: 127.0.0.1
Enter Start Port: 1
Enter End Port: 2
Open Ports not found

## Skills Learned

- Socket programming
- TCP port scanning
- Network reconnaissance
- Python automation
- Service identification

## Future Improvements

- Export results to CSV
- Add timeout handling
- Multithreaded scanning
- Banner grabbing
- Service version detection