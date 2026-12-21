from pydantic import BaseModel
from typing import Optional

class RetrofitState(BaseModel):
  cobol_code: str=""
  analysis:str=""
  migration_plan:str=""
  python_code:str=""
  test_code:str=""
  test_results:str=""
  reflection_feedback:str=""
  status:str="started"
  retry_count:int=0
  error:Optional[str]=None