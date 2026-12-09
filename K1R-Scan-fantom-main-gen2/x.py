

import  random,datetime
from time import sleep

#import ipapi

from modul.data_save_json import Save 
from modul.invitation import invit
from modul.ip_gen import GeneratorIP
from modul import theme

from TCPCORE.TcpCore import  ScanTcpPorts,BannerTcp


def core():
    def start_func():
        invit_start = invit()
        print(+invit_start)

    def ip_func():
        gen_ip = GeneratorIP()
        ip = gen_ip.gen()
        print(f'🎲 {ip[-1]}')
        return ip[-1]

    def core_scan(*,ip):
        scan = ScanTcpPorts(ip=ip)
        scan_resp = scan()
        if scan_resp[0]:
            print(f'{theme.GREEN}🎯IP:\t{ip}🎯{theme.END}')
            print(f'{theme.GREEN}🚪open ports:\t{scan_resp[1]}{theme.END}')
            banner_scan = BannerTcp(ip=ip,ports=scan_resp[1])
            banners = banner_scan()
            if banners:
                print(f'{theme.GREEN}🏁banners🏁:{theme.END}\n',banners)
                #place_ip = ipapi.location(ip=ip)
                #place_ip = {"city":place_ip.get("city")}
                place_ip = None
            else:
                print(f'{theme.RED}✖️ 0 banners{theme.END}')
                place_ip = None
        else:
            print(f'{theme.RED}✖️ 0 no connect{theme.END}')
            banners = {}
        return scan_resp,banners#,place_ip


    

    def save_json_data():
        print(f'{theme.CYAN}💾Save💾{theme.END}')
        save = Save(ip=ip,ports=ports,banners=banners,place=None,date=today.isoformat())
        +save
    start_func()
    try:
        while True:
            today = datetime.date.today()
            sleep(random.uniform(0.1,1.5))
            resp  = core_scan(ip=ip_func())
            banners = resp[-1]
            ip_bool,ports,ip = resp[0]
            if ip_bool:
                save_json_data()
    except KeyboardInterrupt:
        print('KeyboardInterrupt')

    



if __name__ == '__main__':
    core()


