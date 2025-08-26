import uvicorn
from fastapi import FastAPI
from fetcher_data.manager_fetcher import ManagerFetcher


import logging
app=FastAPI()
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


manager=ManagerFetcher()
manager.run_fetcher()

@app.get("/publish")
def send_data():
    try:
        manager.send_data()
    except Exception as e:
       return {"dont success", "error", e}



# #
# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8000)
