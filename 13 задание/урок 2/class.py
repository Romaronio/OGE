from ipaddress import ip_network

# from ipaddress import *
# net = ip_network('172.95.116.174/255.255.192.0', 0)
# for ip in net:
#     print(ip)


# net = ip_network('172.16.160.0/255.255.240.0', 0)
# k = 0
# for ip in net:
#     if bin(int(ip)).count('1') % 2 == 0:
#         k += 1
# print(k)

# 192.191.253.0
# 192.191.254.0
# net = ip_network('192.168.12.207/255.192.0.0', 0)
# for ip in net:
#     print(ip)
    # print(bin(int(ip))[2:].count('1'), bin(int(ip))[2:].count('0'))
    # if bin(int(ip))[2:].count('1') == bin(int(ip))[2:].count('0'):
    #     print(ip)

#
# net = ip_network('172.95.116.174/255.255.192.0', 0)
# for ip in net:
#     # print(ip)
#     if bin(int(ip)).count('1') % 5 == 0:
#         print(ip)
#         print(172 + 95 + 64 + 15)
#         break

# from ipaddress import *
# net = ip_network('205.99.68.249/255.255.248.0',0)
# for ip in net:
#     print(ip)


# from ipaddress import *
# net = ''
# for mask in range(32):
#     net = ip_network(f'84.32.84.32/{mask}', 0)
#
# for ip in net:
#     if bin(int(ip)).count('1') == 19:
#         print(ip)



# 000000000.01001011.00000000
# 111111111.11111111.11100000
# 000000000.01001011.00010000
# print(2 ** 8 - 2)

# from ipaddress import *
# for mask in range(17):
#     net = ip_network(f'111.233.75.0/{16 + mask}', 0)
#     for ip in net:
#         if ip == '111.233.75.16':
#             print(ip)


# from ipaddress import *
# net = ip_network('102.162.200.51/255.255.255.0', 0)
# for ip in net:
#     print(ip)
# print(102+162+200+254)


# 11111000.00000000
# print(int('11111000', 2))
# ip1 = '193.45.192.104'
# ip2 = '193.45.206.210'
# for mask in range(16):
#     net1 = ip_network(f'193.45.192.104/{16 + mask}', 0)
#     net2 = ip_network(f'193.45.206.210/{16 + mask}', 0)
#     if net1 != net2:
#         print(mask)




# 255.255.255.240
11110000
from itertools import *
k = 0
for i in permutations([0, 1], r=4):
    print(i)
    k += 1
print(k)
















