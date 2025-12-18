from enum import Enum

class BookStatus(str, Enum):
    available = "available"
    borrowed = "borrowed"
    reserved = "reserved"
    maintenance = "maintenance"

class MemberStatus(str, Enum):
    active = "active"
    suspended = "suspended"

class TransactionStatus(str, Enum):
    active = "active"
    returned = "returned"
    overdue = "overdue"
