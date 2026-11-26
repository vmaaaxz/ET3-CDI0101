import requests
import json
import urllib3

# Deshabilitar advertencias del certificado SSL del laboratorio
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# URL del router CSR1000V
url = "https://192.168.56.102/restconf/data/ietf-interfaces:interfaces/interface=Loopback55"

# Headers para RESTCONF
headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}

# Credenciales de autenticación
auth = ("cisco", "cisco123!")

# Cuerpo JSON para crear la interfaz
body = {
    "ietf-interfaces:interface": {
        "name": "Loopback55",
        "description": "Maximiliano Arratia",
        "type": "iana-if-type:softwareLoopback",
        "enabled": True,
        "ietf-ip:ipv4": {
            "address": [
                {
                    "ip": "172.16.55.1",
                    "netmask": "255.255.255.0"
                }
            ]
        }
    }
}

# Enviar petición PUT al router
response = requests.put(
    url,
    headers=headers,
    auth=auth,
    data=json.dumps(body),
    verify=False
)

# Mostrar respuesta
print("Código HTTP:", response.status_code)
print("Respuesta del router:", response.text)

if response.status_code in [200, 201, 204]:
    print("Interfaz Loopback55 creada correctamente.")
else:
    print("Error al crear la interfaz.")
