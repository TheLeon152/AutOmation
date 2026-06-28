from enum import Enum

class ConflictType(str, Enum):
    WORKING_HOURS = "working_hours"
    MEETING_OVERLAP = "meeting_overlap"
    FOCUS_BLOCK_OVERLAP = "focus_block_overlap"