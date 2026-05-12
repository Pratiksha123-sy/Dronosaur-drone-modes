import socket

def configure_static_ip(ip, subnet_mask, gateway):
    """
    Function to configure and validate a static IP address.

    Parameters:
    ip (str): The static IP address.
    subnet_mask (str): The subnet mask.
    gateway (str): The default gateway.

    Returns:
    bool: True if the configuration is valid, False otherwise.
    """
    def is_valid_ip(address):
        try:
            socket.inet_aton(address)
            return True
        except socket.error:
            return False

    # Validate IP, subnet mask, and gateway
    if not all(map(is_valid_ip, [ip, subnet_mask, gateway])):
        print("Invalid IP, subnet mask, or gateway.")
        return False

    # Simulate applying configuration
    print("Configuring static IP...")
    print(f"IP Address: {ip}")
    print(f"Subnet Mask: {subnet_mask}")
    print(f"Gateway: {gateway}")
    print("Static IP configured successfully.")
    return True

# Example usage
static_ip = "192.168.1.100"
subnet_mask = "255.255.255.0"
gateway = "192.168.1.1"

if configure_static_ip(static_ip, subnet_mask, gateway):
    print("Configuration applied successfully.")
else:
    print("Configuration failed.")
