from fastapi import APIRouter
from core.time.ntp_service import NtpService

# include_in_schema=False → NÃO aparece na documentação
router_ntp = APIRouter(
    prefix="/time",
    tags=["tempo"],
    include_in_schema=False # 🔥 NÃO aparece nas docs
)

ntp_service = NtpService(server="a.ntp.br")

@router_ntp.get("/")
async def get_ntp_time():
    """
    Endpoint oculto que retorna o horário oficial (apenas para testes internos).
    """
    sp_time = ntp_service.get_time_sp()

    if sp_time:
        return {
            "hora_oficial": sp_time.strftime("%Y-%m-%d %H:%M:%S %Z"),
            "fonte": "a.ntp.br"
        }
    else:
        return {"erro": "Falha ao consultar NTP"}
