import uvicorn
from fastapi import FastAPI
from insert_to_data import InsertToData

app = FastAPI()
to_data=InsertToData()
to_data.consume_messages()
@app.get("/messages")
def get_messages():

    messages = to_data.get_data()
    return {"messages": messages}

# if __name__ == "__main__":
#     to_data.consume_messages()
#     uvicorn.run(app, host="0.0.0.0", port=8000)
#
#
#



