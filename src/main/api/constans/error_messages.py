from enum import StrEnum


class ErrorMessages(StrEnum):
    # Credit request
    INVALID_CREDIT_REQUEST = "Amount must be between 5000 and 15000"
    USER_ALREADY_HAS_ACTIVE_CREDIT = "Only one active credit allowed per user"
    INVALID_ROLE = "Forbidden: ROLE_CREDIT access required"
    UNKNOWN_CREDIT_REQUEST = "Account {} not found or does not belong to userId {}"

    # Credit repayment
    INSUFFICIENT_CREDIT_REPAY = "The amount is not enough."
    INSUFFICIENT_FUNDS = "Insufficient funds"
    CREDIT_NOT_FOUND = "Credit with ID {} was not found or does not belong to the user"
    CREDIT_ACCOUNT_NOT_FOUND_OR_NOT_OWNED = "Account {} not found or does not belong to userId {}"

    # Transfer
    INVALID_TRANSFER = "Amount must be between 500 and 10000"
    INSUFFICIENT_TRANSFER = ("Insufficient funds. Current balance: {:.2f},"
                             " required: {:.2f}")
    TRANSFER_UNAUTHORIZED = "JWT Token not found"
    ADMINS_CANNOT_TRANSFER = "Admins cannot deposit"
    TRANSFER_ACCOUNT_NOT_FOUND = "Account with ID {} not found"
