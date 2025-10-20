import ipaddress

def calculate_subnet_info(ip_with_prefix):
    # Create an IP interface object from input like '192.168.1.10/24'
    ip_interface = ipaddress.ip_interface(ip_with_prefix)
    
    network = ip_interface.network
    subnet_mask = network.netmask
    network_address = network.network_address
    broadcast_address = network.broadcast_address
    num_hosts = network.num_addresses - 2 if network.num_addresses > 2 else network.num_addresses
    usable_range_start = network_address + 1 if num_hosts > 0 else network_address
    usable_range_end = broadcast_address - 1 if num_hosts > 0 else broadcast_address
    
    print(f"IP Address: {ip_interface.ip}")
    print(f"Subnet Mask: {subnet_mask}")
    print(f"Network Address: {network_address}")
    print(f"Broadcast Address: {broadcast_address}")
    print(f"Usable IP Range: {usable_range_start} - {usable_range_end}")
    print(f"Total Usable Hosts: {num_hosts}")

if __name__ == "__main__":
    user_input = input("Enter IP address with CIDR (e.g., 192.168.1.10/24): ")
    calculate_subnet_info(user_input)
