import requests
import netmiko
import json
from netmiko import ConnectHandler

# Configuración del router Cisco CSR1000V
cisco1 = {
    "ip": "192.168.56.102",
    "device_type": "cisco_ios",
    "username": "cisco",
    "password": "cisco123!"
}

# Comandos que ejecutaremos en el router
commands = [
    "show ip interface brief",
    "show running-config",
    "show version"
]

try:
    # Establecer conexión SSH con el router
    with ConnectHandler(**cisco1) as net_connect:

        print("CONEXION SSH ESTABLECIDA CORRECTAMENTE")
        print("=" * 60)

        # Ejecutar cada comando
        for command in commands:

            print("\nCOMANDO EJECUTADO:", command)
            print("=" * 60)

            output = net_connect.send_command(command)

            print(output)
            print("=" * 60)

except Exception as e:
    print("ERROR DE CONEXION:")
    print(e)
