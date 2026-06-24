from fastapi import FastAPI, HTTPException

from app.data import DATA, RESOURCE_META

app = FastAPI(title="Sample REST API", description="JSONPlaceholder-style mock API built with TDD")


@app.get("/")
def root():
    return {"message": "Sample REST API", "resources": RESOURCE_META}


def _register_resource(name: str):
    collection = DATA[name]

    @app.get(f"/{name}")
    def list_items():
        return collection

    @app.get(f"/{name}/{{item_id}}")
    def get_item(item_id: int):
        for item in collection:
            if item["id"] == item_id:
                return item
        raise HTTPException(status_code=404, detail=f"{name[:-1].capitalize()} not found")


for resource in DATA:
    _register_resource(resource)
