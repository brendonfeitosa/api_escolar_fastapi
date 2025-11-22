from fastapi import FastAPI
import uvicorn

from core.aluno.aluno_controller import aluno_controller
from core.time.ntp_middleware import ntp_middleware
from core.time.ntp_controller import router_ntp  # opcional, mas oculto no Swagger

app = FastAPI()

# Middleware: adiciona horário oficial
app.middleware("http")(ntp_middleware)

# Registrando routers
app.include_router(aluno_controller)

# Endpoint interno (oculto no Swagger)
app.include_router(router_ntp)

# Executando o servidor
if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
