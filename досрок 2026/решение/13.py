from ipaddress import *
net = ip_network('146.180.173.153/255.192.0.0', 0)
mas = []
for ip in net:
    mas.append(ip)

print(mas, 146 + 191 + 255 + 254)