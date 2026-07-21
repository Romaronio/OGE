from ipaddress import *
k = 0
net = ip_network('112.159.136.144/255.255.255.248', 0)
for ip in net:
    print(ip)
    ip = bin(int(ip))[2:]
    if ip.count('1') % 4 != 0:
        print(ip, ip.count('1'))
        k += 1
print(k)
