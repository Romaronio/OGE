from ipaddress import ip_network

ip1 = '193.45.192.104'
ip2 = '193.45.206.210'

for i in range(1, 9):
    mask = 16 + i
    net1 = ip_network(f'{ip1}/{mask}', strict=False)
    net2 = ip_network(f'{ip2}/{mask}', strict=False)
    if net1 != net2:
        mask_byte3 = int('1' * i + '0' * (8 - i), 2)
        print(mask_byte3)
        break
