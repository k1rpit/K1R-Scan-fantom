import json


class Save:
    def __init__(self,*,ip: str,ports: list[int],banners: dict[int,str],place: dict | None, date: str) -> None:
        self.ip = ip
        self.open_ports = ports
        self.banners = banners
        self.place = place
        self.json_data_raw = {}
        self.date = date

    def __pos__(self):
        self.json_data_raw['ip'] = self.ip
        self.json_data_raw['open_ports'] = self.open_ports
        self.json_data_raw['banners'] = self.banners
        self.json_data_raw['place'] = self.place
        self.json_data_raw['date'] = self.date
        json_data = json.dumps(self.json_data_raw)

        with open('saved-data/log.json', 'a') as file:
            file.write(json_data+ '\n')



    

