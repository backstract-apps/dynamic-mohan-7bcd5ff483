from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any


class ReadAppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any
    class Config:
        from_attributes = True


class Ghost(BaseModel):
    id: int
    current_wpm: float
    total_races_counted: int
    last_updated_dt: Optional[str]=None


class ReadGhost(BaseModel):
    id: int
    current_wpm: float
    total_races_counted: int
    last_updated_dt: Optional[str]=None
    class Config:
        from_attributes = True


class GhostHistory(BaseModel):
    id: int
    ghost_id: int
    wpm_snapshot: float
    total_races_at_snapshot: int
    triggered_by_race_id: Optional[Union[int, float]]=None
    recorded_at: Optional[str]=None


class ReadGhostHistory(BaseModel):
    id: int
    ghost_id: int
    wpm_snapshot: float
    total_races_at_snapshot: int
    triggered_by_race_id: Optional[Union[int, float]]=None
    recorded_at: Optional[str]=None
    class Config:
        from_attributes = True


class Prompts(BaseModel):
    id: int
    content: str
    word_count: int
    difficulty: str
    is_active: int


class ReadPrompts(BaseModel):
    id: int
    content: str
    word_count: int
    difficulty: str
    is_active: int
    class Config:
        from_attributes = True


class RaceKeystrokeSnapshots(BaseModel):
    id: int
    race_id: int
    elapsed_seconds: int
    player_wpm_at_second: int
    player_char_position: int
    ghost_char_position: int


class ReadRaceKeystrokeSnapshots(BaseModel):
    id: int
    race_id: int
    elapsed_seconds: int
    player_wpm_at_second: int
    player_char_position: int
    ghost_char_position: int
    class Config:
        from_attributes = True


class Races(BaseModel):
    id: int
    prompt_id: int
    player_name: Optional[str]=None
    wpm: int
    accuracy: float
    ghost_wpm_at_race: float
    created_at: Optional[str]=None


class ReadRaces(BaseModel):
    id: int
    prompt_id: int
    player_name: Optional[str]=None
    wpm: int
    accuracy: float
    ghost_wpm_at_race: float
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    id: int
    email: str
    password: str
    created_at: Optional[str]=None


class ReadUsers(BaseModel):
    id: int
    email: str
    password: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True




class PostPrompts(BaseModel):
    id: Union[int, float] = Field(...)
    content: str = Field(..., max_length=100)
    word_count: Union[int, float] = Field(...)
    difficulty: str = Field(..., max_length=10)
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutPromptsId(BaseModel):
    id: Union[int, float] = Field(...)
    content: str = Field(..., max_length=100)
    word_count: Union[int, float] = Field(...)
    difficulty: str = Field(..., max_length=10)
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostRaceKeystrokeSnapshots(BaseModel):
    id: Union[int, float] = Field(...)
    race_id: Union[int, float] = Field(...)
    elapsed_seconds: Union[int, float] = Field(...)
    player_wpm_at_second: Union[int, float] = Field(...)
    player_char_position: Union[int, float] = Field(...)
    ghost_char_position: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutRaceKeystrokeSnapshotsId(BaseModel):
    id: Union[int, float] = Field(...)
    race_id: Union[int, float] = Field(...)
    elapsed_seconds: Union[int, float] = Field(...)
    player_wpm_at_second: Union[int, float] = Field(...)
    player_char_position: Union[int, float] = Field(...)
    ghost_char_position: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppUserAnalytics(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutAppUserAnalyticsId(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostGhostHistory(BaseModel):
    id: Union[int, float] = Field(...)
    ghost_id: Union[int, float] = Field(...)
    wpm_snapshot: Any = Field(...)
    total_races_at_snapshot: Union[int, float] = Field(...)
    triggered_by_race_id: Optional[Union[int, float]]=None
    recorded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutGhostHistoryId(BaseModel):
    id: Union[int, float] = Field(...)
    ghost_id: Union[int, float] = Field(...)
    wpm_snapshot: Any = Field(...)
    total_races_at_snapshot: Union[int, float] = Field(...)
    triggered_by_race_id: Optional[Union[int, float]]=None
    recorded_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostGhost(BaseModel):
    id: Union[int, float] = Field(...)
    current_wpm: Any = Field(...)
    total_races_counted: Union[int, float] = Field(...)
    last_updated_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGhostId(BaseModel):
    id: Union[int, float] = Field(...)
    current_wpm: Any = Field(...)
    total_races_counted: Union[int, float] = Field(...)
    last_updated_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRaces(BaseModel):
    id: Union[int, float] = Field(...)
    prompt_id: Union[int, float] = Field(...)
    player_name: Optional[str]=None
    wpm: Union[int, float] = Field(...)
    accuracy: Any = Field(...)
    ghost_wpm_at_race: Any = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRacesId(BaseModel):
    id: Union[int, float] = Field(...)
    prompt_id: Union[int, float] = Field(...)
    player_name: Optional[str]=None
    wpm: Union[int, float] = Field(...)
    accuracy: Any = Field(...)
    ghost_wpm_at_race: Any = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPromptsIdQueryParams(BaseModel):
    """Query parameter validation for get_prompts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRaceKeystrokeSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for get_race_keystroke_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRaceKeystrokeSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_race_keystroke_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromptsIdQueryParams(BaseModel):
    """Query parameter validation for delete_prompts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for get_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGhostHistoryIdQueryParams(BaseModel):
    """Query parameter validation for get_ghost_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGhostIdQueryParams(BaseModel):
    """Query parameter validation for get_ghost_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGhostIdQueryParams(BaseModel):
    """Query parameter validation for delete_ghost_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRacesIdQueryParams(BaseModel):
    """Query parameter validation for get_races_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRacesIdQueryParams(BaseModel):
    """Query parameter validation for delete_races_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGhostHistoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_ghost_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
