import ntplib
from datetime import datetime, timezone
import pytz

class NtpService:
    def __init__(self, server="a.ntp.br"):
        self.server = server

    def get_time_sp(self):
        """
        Retorna a hora oficial de São Paulo usando NTP (a.ntp.br)
        """
        try:
            ntp = ntplib.NTPClient()
            response = ntp.request(self.server, version=3)

            # Horário UTC retornado pelo NTP
            utc_time = datetime.fromtimestamp(response.tx_time, tz=timezone.utc)

            # Converte para fuso horário de São Paulo
            sp_tz = pytz.timezone("America/Sao_Paulo")
            sp_time = utc_time.astimezone(sp_tz)

            return sp_time

        except Exception as e:
            print(f"Erro ao consultar NTP: {e}")
            return None
