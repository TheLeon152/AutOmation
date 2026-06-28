from pydantic import BaseModel, Field

class SetContextSwitch(BaseModel):
    from_id: int = Field(gt=0)
    to_id: int = Field(gt=0)
    value: float                    #maybe later: value: float = Field(ge=0.0, le=1.0)