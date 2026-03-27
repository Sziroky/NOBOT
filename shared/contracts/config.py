"""Verification of the configuration file for the data service."""\

from pydantic import BaseModel, Field, model_validator
from typing import Optional
from datetime import datetime
from enum import Enum
import os

class AppConfig(BaseModel):
    pass