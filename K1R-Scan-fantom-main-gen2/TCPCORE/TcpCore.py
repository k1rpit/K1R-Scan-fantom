import socket


class ScanTcpPorts():
    def __init__(self,*,ip: str) -> None:
        self.ip = ip
        self.open_ports = []


    def scan(self,ports: str,timeout: float) -> tuple[bool,int,str]:
        for port in ports:
            with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
                sock.settimeout(timeout)
                sock_conn = sock.connect_ex((self.ip,port))
                if sock_conn == 0:
                    self.open_ports.append(port)
        return bool(self.open_ports),self.open_ports,self.ip


    def __pos__(self) -> None:
        self.ports_agr = [554,21,20,22,23,25,53,80,111,135,137,139,443,445,873,1443,2049,2375,3389,3306,5432,6443,5800,5900,5901,5902,5985,5986,6379,8080,8443,9200,10250]
        return self.scan(self.ports_agr,0.7)
        
       

    def __invert__(self) -> None:
        self.ports_alt = [8000, 8008, 8888,4443, 9443, 10443,22222, 2022, 2200, 222,3390, 3388, 13389, 33890,5903,2121, 21212, 2021, 990,9050,10808,3307, 33060]
        return self.scan(self.ports_alt,2)

    def __neg__(self) -> None:
        self.ports_st = [80,3389,2222,443,22]
        return self.scan(self.ports_st,3.5)

    def __call__(self) -> None:
        self.ports_base = [80,3389,21,2222,445,5900,25,23,443,22,554]
        return self.scan(self.ports_base,1.5)


    def __abs__(self) -> None:
        self.ports = list(range(65535))
        return self.scan(self.ports,0.3)

    def __str__(self) -> str:
        return f'DATA SOCK:\nopen ports:\t{self.open_ports}\tIP:{self.ip}'




class SingleScanTcp:
    def __init__(self,ip: str,port: int,timeout: float) -> None:
        self.ip = ip
        self.port = port
        self.timeout = timeout


    def __bool__(self) -> bool:
        if type(self.ip) == str and type(self.port) == int and type(self.timeout) == float:
            return True
        else:
            return False

    def  __pos__(self) -> tuple[bool,int,str]:
        if self:
            with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
                sock.settimeout(self.timeout)
                sock_req = sock.connect_ex((self.ip,self.port))
                if sock_req == 0:
                    conn_resp = True
                else:
                    conn_resp = False

            return conn_resp,self.port,self.ip
        else:
            return False

    def __str__(self) -> str:
        return f'DATA SOCK:\nip:\t{self.ip} port:\t{str(self.port)} timeout:\t{str(self.timeout)}'



    

class BannerTcp:
    def __init__(self,ip,ports):
        self.ip = ip;self.ports = ports
        self.banners = {}

    def __call__(self):
        for port in self.ports:
            with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
                sock.settimeout(4.45)
                conn_ex = sock.connect_ex((self.ip,port))
                if conn_ex == 0:
                    try:
                        sock.sendall(b'HEAD / HTTP/1.0\r\n\r\n')
                        banner = sock.recv(2048)
                        self.banners[port] = banner.decode('utf-8',errors='ignore') + '\n'
                    except socket.error:
                        pass
                    except socket.timeout:
                        pass

        return self.banners


