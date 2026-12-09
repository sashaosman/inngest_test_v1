import fastapi
import inngest.fast_api

from .functions import FUNCTIONS, client

app = fastapi.FastAPI(title="orderflow inngest test")
inngest.fast_api.serve(app, client, FUNCTIONS)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8288)
