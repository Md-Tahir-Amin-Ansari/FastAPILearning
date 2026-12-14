from enum import Enum

class Priority(str, Enum):
    LOW='low'
    MEDIUM='medium'
    HIGH='high'

class Tags(str, Enum):
    WORK='work'
    PERSONAL='personal'
    SHOPPING='shopping'
    HEALTH='health'
    ENTERTAINMENT='entertainment'
    OTHERS='others'