from pydantic import BaseModel
from typing import Dict


class RunGraphRequest(BaseModel):
    graph_id: str
    initial_state: Dict
