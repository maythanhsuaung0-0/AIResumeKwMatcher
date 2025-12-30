from pydantic import Field, BaseModel, model_validator
from typing import List, Union, Any, Dict
import json

#
# class AnalysisSection(BaseModel):
#     WorkingStyle: Union[List[str], None] = Field(None, alias="Working Style")
#     Educational_Background: Union[str, None] = Field(
#         None, alias='Educational Background')
#     Core_Technical_Skills: Union[List[str], None] = Field(
#         None, alias='Core Technical Skills')
#     title: str = Field(
#         description="The name of the analysis section, e.g., 'Working Style'.")
#     content: List[str] = Field(
#         description="A list of 2-3 extracted sentences or key points for this section.")
#


class AnalysisItem(BaseModel):
    workingStyle: List[str] = Field(description="2-3 descriptive adjectives")
    professionalSummary: str = Field(description="One sentence summarizing achievements")
    education: str = Field(description="Highest degree, university, and year")
    skills: List[str] = Field(description="5-7 hard technical skills")


class Resume(BaseModel):
    analysis: List[AnalysisItem] # This ensures the "analysis" key is always a list
