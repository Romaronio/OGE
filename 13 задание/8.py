from ipaddress import *
m = ''
for mask in range(33):
    net = ip_network(f'98.162.71.64/{mask}', 0)
    for ip in net:
        if ip == '231.32.255.131':
            m = ip
print(m)