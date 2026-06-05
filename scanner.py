import socket

ip_addr = input("Enter IP: ")
star_port_number = int(input("Enter Start Port: "))
end_port_number = int(input("Enter End Port: "))

open_port = 0

services = {
    80: "HTTP",
    443: "HTTPS",
    22: "SSH"
}

for i in range(star_port_number, end_port_number+1):
    sock = socket.socket()

    result = sock.connect_ex((ip_addr, i))

    if i in services and result == 0:
        print(f"Port {i} is OPEN ({services[i]})")
        open_port += 1
         
    elif result == 0:
        print(f"Port {i} is OPEN")
        open_port += 1    

    sock.close()

if open_port == 0:
        print(f"Open Ports not found")