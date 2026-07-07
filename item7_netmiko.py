from netmiko import ConnectHandler

router = {
    "device_type": "cisco_xe",
    "host": "192.168.56.111",
    "username": "cisco",
    "password": "cisco123!",
    "port": 22
}

print("Conectando al router...")

sshCli = ConnectHandler(**router)

print("Conexión exitosa.\n")

config_commands = [

    "ipv6 unicast-routing",

    "router ospf 10",
    "router-id 1.1.1.1",
    "passive-interface default",
    "no passive-interface GigabitEthernet1",

    "ipv6 router ospf 10",
    "router-id 1.1.1.1",

    "interface GigabitEthernet1",
    "ip ospf 10 area 0",
    "ipv6 ospf 10 area 0",

    "exit"
]

print("Configurando OSPF...\n")

resultado = sshCli.send_config_set(config_commands)

print(resultado)

print("\n   ---RUNNING CONFIG OSPF---\n")
print(
    sshCli.send_command(
        "show running-config | section ospf"
    )
)

print("\n   ---SHOW IP INTERFACE BRIEF---\n")

print(
    sshCli.send_command(
        "show ip interface brief"
    )
)

print("\n   ---RUNNING CONFIG---\n")
print(
    sshCli.send_command(
        "show running-config"
    )
)

print("\n   ---SHOW VERSION---\n")
print(
    sshCli.send_command(
        "show version"
    )
)

sshCli.disconnect()

print("\nConexión finalizada.")
