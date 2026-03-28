"""Verification of the configuration file for the data service."""\

from pydantic import BaseModel, Field, model_validator
from typing import Optional, List, Any, Dict
from datetime import datetime
from enum import Enum
import os

class WorkflowSteps(BaseModel):
    """" Model for processing steps. Here user defines what function and parameter he/she want to use on the processing part.
    """
    name: str = Field(...,
                      description="Name of the action that will be performed."
                      )
    param: Dict[str, Any] = Field(default_factory=dict,
                                  description="Parameters for the function to execute."
                                  )

class AppConfig(BaseModel):
    """Main Contract for the configuration file. Handles the parameters across the services. Unifies the configurations
    """
    source: str = Field(...,
                        description="Input source - a file or folder"
                        )
    output: str = Field(None,description="Output directory for processed data. \
                        If not provided will be created on the same level as the source path"
                        )
    processing_steps: Optional[List[WorkflowSteps]]  = Field(default_factory=None,
                                                       description="List of steps to perform during processing."
                                                       )
    
    @model_validator
    def default_output(self):
        """If no output directory is provided, create one in the same level as source path"""
        if not self.output:
            self.output = os.path.join(os.path.join(self.source, "output"))
        return self
    
    @classmethod
    def from_yaml(cls, file_path: str) -> 'AppConfig':
        pass
