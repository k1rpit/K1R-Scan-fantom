
import argparse
import  random,datetime
from time import sleep

#import ipapi

from modul.data_save_json import Save 
from modul.invitation import invit
from modul.ip_gen import GeneratorIP
from modul import theme

from TCPCORE.TcpCore import  ScanTcpPorts,BannerTcp


def core(args):




    def start_func():
        invit_start = invit()
        print(+invit_start)

    def ip_func():
        gen_ip = GeneratorIP()
        ip = gen_ip.gen()
        print(f'🎲 {ip[-1]}')
        return ip[-1]

    def core_scan(*,ip):
        scan_resp = None 
        scan = ScanTcpPorts(ip=ip)

        if args.aggressive:
            print(f'🔥 {theme.UNDERLINE}MODE{theme.END} :: {theme.RED}{theme.BOLD}AGGRESSIVE{theme.END}')
            scan_resp = +scan
        elif args.stealth:
            print(f'👻 {theme.UNDERLINE}MODE{theme.END} :: {theme.PURPLE}{theme.BOLD}STEALTH{theme.END}')
            scan_resp = -scan
        elif args.absolute:
            print(f'🌐 {theme.UNDERLINE}MODE{theme.END} :: {theme.CYAN}{theme.BOLD}ABSOLUTE{theme.END}')
            scan_resp = abs(scan)
        elif args.alternative:
            print(f'🔀 {theme.UNDERLINE}MODE{theme.END} :: {theme.YELLOW}{theme.BOLD}ALTERNATIVE{theme.END}')
            scan_resp = ~scan
        elif args.common:
            print(f'⚙️ {theme.UNDERLINE}MODE{theme.END} :: {theme.GREEN}{theme.BOLD}COMMON{theme.END}')
            scan_resp = scan()
        else:
            print(f'⚙️ {theme.UNDERLINE}MODE{theme.END} :: {theme.GREEN}{theme.BOLD}COMMON{theme.END}')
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
    parser_argv = argparse.ArgumentParser(
        prog='x.py',
        usage='python3 x.py [-a | -s | -A | -al | -c]',
        description='K1R-Scan-fantom :: Random IP target port scanner & banner grabber / Сканер портов и граббер баннеров по случайным IP',
        epilog='Examples / Примеры:  python3 x.py -s  |  python3 x.py -a  |  python3 x.py -c'
    )




    parser_argv.add_argument('-s', '--stealth', action='store_true', help='Enable stealth mode / Включить стелс-режим')

    parser_argv.add_argument('-a', '--aggressive', action='store_true', help='Enable aggressive mode /Включить агрессивный режим')

    parser_argv.add_argument('-A', '--absolute', action='store_true', help='Enable absolute scan (all ports) / Включить абсолютное сканирование (все порты)')

    parser_argv.add_argument('-al', '--alternative', action='store_true', help='Enable alternative mode / Включить альтернативный режим')

    parser_argv.add_argument('-c', '--common', action='store_true', help='Enable common mode / Включить обычный режим'
)

    

    args = parser_argv.parse_args() 

    core(args=args)
 