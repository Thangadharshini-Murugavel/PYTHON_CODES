"""Customer model."""


class Customer:
    def __init__(
        self, customer_id: str, name: str, email: str, phone: str
    ) -> None:
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone

    def display_details(self) -> None:
        print("Customer ID:", self.customer_id)
        print("Name:", self.name)
        print("Email:", self.email)
        print("Phone:", self.phone)

    def to_dict(self) -> dict[str, str]:
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Customer":
        return cls(
            data["customer_id"], data["name"], data["email"], data["phone"]
        )