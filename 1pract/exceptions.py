class UserAlreadyExistsError(Exception):
    def __init__(self, field: str):
        super().__init__(f"User with this {field} already exists")
        self.field = field


class UserNotFoundError(Exception):
    def __init__(self, user_id: int):
        super().__init__(f"No user with such id: {user_id}")
        self.user_id = user_id
