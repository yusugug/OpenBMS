"""Read-only Modbus TCP example for authorized lab equipment."""
import argparse
from pymodbus.client import ModbusTcpClient

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("host")
    p.add_argument("--port",type=int,default=502)
    p.add_argument("--address",type=int,default=0)
    p.add_argument("--device",type=int,default=1)
    a=p.parse_args()
    client=ModbusTcpClient(a.host,port=a.port,timeout=3)
    try:
        if not client.connect():
            raise SystemExit("Connection failed")
        result=client.read_holding_registers(a.address,count=1,device_id=a.device)
        if result.isError():
            raise SystemExit(str(result))
        print(result.registers[0])
    finally:
        client.close()

if __name__=="__main__":
    main()
