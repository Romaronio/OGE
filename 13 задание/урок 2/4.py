from ipaddress import *
mas = []
net = ip_network('172.95.116.174/255.255.192.0', 0)
for ip in net:
    if f'{ip:b}'.count('1') % 5 == 0:
        mas.append(ip) 
print(mas[0])   