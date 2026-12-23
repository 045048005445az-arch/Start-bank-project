from enum import StrEnum


class ErrorMessages(StrEnum):
    # Credit request
    INVALID_CREDIT_REQUEST = "Amount must be between 5000 and 15000"
    USER_ALREADY_HAS_ACTIVE_CREDIT = "Only one active credit allowed per user"

    # Credit repayment
    INSUFFICIENT_CREDIT_REPAY = "The amount is not enough."
    INSUFFICIENT_FUNDS = "Insufficient funds"

    # Transfer
    INVALID_TRANSFER = "Amount must be between 500 and 10000"
