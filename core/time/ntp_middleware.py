from core.time.ntp_service import NtpService
from email.utils import formatdate

ntp_service = NtpService(server="a.ntp.br")

APP_SERVER_NAME = "local"   # 🔥 Você pode mudar para "produção", "homologação", etc.

async def ntp_middleware(request, call_next):
    response = await call_next(request)

    sp_time = ntp_service.get_time_sp()

    if sp_time:
        # Horário padrão SP
        response.headers["X-Official-Time"] = sp_time.strftime("%Y-%m-%d %H:%M:%S %Z")

        # 🔥 Novo header destacando que é o horário oficial da aplicação
        response.headers["X-App-Official-Time"] = (
            f"{sp_time.strftime('%Y-%m-%d %H:%M:%S %Z')} (server: {APP_SERVER_NAME})"
        )

    else:
        response.headers["X-Official-Time"] = "Erro ao consultar NTP"
        response.headers["X-App-Official-Time"] = "Erro ao consultar NTP"

    return response
