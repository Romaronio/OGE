from ipaddress import *
mas = []
net = ip_network('192.168.12.207/255.192.0.0', 0)
for ip in net:
    if f'{ip:b}'.count('1') == f'{ip:b}'.count('0'):
        mas.append(ip)
print(mas[-1])