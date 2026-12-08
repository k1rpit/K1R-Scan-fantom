import socket
from time import sleep
import secrets
import ipapi
from modul import ip_gen,theme,data_save_json
import datetime
def main() -> None: 
    def start_now() -> None:
        print(f'''{theme.RED}
    --------------------------------------------------------------------------------------------------------
    ██░└┐░░░░░░░░░░░░░░░░░┌┘░██
    ██░░└┐░░░░░░░░░░░░░░░┌┘░░██
    ██░░┌┘▄▄▄▄▄░░░░░▄▄▄▄▄└┐░░██
    ██▌░│██████▌░░░▐██████│░▐██
    ███░│▐███▀▀░░▄░░▀▀███▌│░███
    ██▀─┘░░░░░░░▐█▌░░░░░░░└─▀██
    ██▄░░░▄▄▄▓░░▀█▀░░▓▄▄▄░░░▄██
    ████▄─┘██▌░░░░░░░▐██└─▄████
    █████░░▐█─┬┬┬┬┬┬┬─█▌░░█████
    ████▌░░░▀┬┼┼┼┼┼┼┼┬▀░░░▐████
    █████▄░░░└┴┴┴┴┴┴┴┘░░░▄█████                    

    version->V2.1 GEN 2! | Author: K1RPIT
    GitHub: https://github.com/k1rpit/K1R-Scan-fantom
    -------------------------------------------------------------------------------------------------------   {theme.END}''')
                                                                    
    start_now()

    def random_ip_def() -> str:
        ip  = ip_gen.GeneratorIP()
        ip: str=ip.gen()[-1]
        return ip

    def func_save(*,ip_data,ports_data,banners_data,location_data,date_data) -> None:
        save = data_save_json.Save(ip=ip_data,ports=ports_data,banners=banners_data,place=location_data,date=date_data)
        +save


    ports = [23,445,21,2222,80,2121,8443,443,3389,5900,53,25,5901]

    def scan_nm() -> tuple[list,dict| None,dict]:
            print( f'{theme.UNDERLINE}📅{datetime.date.today()}{theme.END}')
            open_ports = []
            baners = {}
            for port in ports:
                with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
                    sock.settimeout(1.93)
                    sock_req_conn = sock.connect_ex((random_ip,port))

                    if sock_req_conn == 0:
                        open_ports.append(port)
                        try:
                            sock.sendall(b'HEAD / HTTP/1.0\r\n\r\n')
                            baner = sock.recv(2048)
                            baners[port] = baner.decode('utf-8',errors='ignore') + '\n'
                        except socket.timeout as error:
                            print(f'💀{theme.RED}{error}{theme.END}💀')
                        except ConnectionResetError as error:
                            print(f'💀{theme.RED}{error}{theme.END}💀')
                        except BrokenPipeError as error:
                            print(f'💀{theme.RED}{error}{theme.END}💀')
                        except OSError as error:
                            print(f'💀{theme.RED}{error}{theme.END}💀')

                        
            if open_ports:
                iP_location = ipapi.location(random_ip)
            else: 
                iP_location = None

            return open_ports,iP_location,baners

    delay = [1,0.1,0.43,3,0.4,0.5,0,1.2,1.3,3.6]
    try:
        while True:
            today = datetime.date.today()
            random_ip = random_ip_def()
            found_ports,ip_location,baners =scan_nm()
            func_save(ip_data=random_ip,ports_data=found_ports,banners_data=baners,location_data=ip_location,date_data=today.isoformat())
            print(f'{theme.GREEN}🎯ip:\t{random_ip} 🚀open ports:\t{found_ports} 🔥location:\t{ip_location}\n{theme.END} banners:\t{baners}')
            sleep(secrets.choice(delay))
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main() 

